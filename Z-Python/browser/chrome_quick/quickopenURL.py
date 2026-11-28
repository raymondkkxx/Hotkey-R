import os
import json
import time
import html
import subprocess
import sys

def chrome_time_to_unix(chrome_ticks):
    try:
        ticks = int(chrome_ticks)
        if ticks <= 0:
            return str(int(time.time()))
        return str((ticks - 11644473600000000) // 1000000)
    except Exception:
        return str(int(time.time()))

def node_to_html(node, indent=4):
    space = ' ' * indent
    lines = []
    node_type = node.get('type')
    name = html.escape(node.get('name', ''))
    add_date = chrome_time_to_unix(node.get('date_added', 0))

    if node_type == 'url':
        url = html.escape(node.get('url', ''))
        lines.append(f'{space}<DT><A HREF="{url}" ADD_DATE="{add_date}">{name}</A>')
    elif node_type == 'folder':
        mod_date = chrome_time_to_unix(node.get('date_modified', 0))
        lines.append(f'{space}<DT><H3 ADD_DATE="{add_date}" LAST_MODIFIED="{mod_date}">{name}</H3>')
        lines.append(f'{space}<DL><p>')
        for child in node.get('children', []):
            lines.extend(node_to_html(child, indent + 4))
        lines.append(f'{space}</DL><p>')
    return lines

def collect_all_urls(node, urls):
    """递归提取节点及其所有子层级中的有效网址"""
    node_type = node.get('type')
    if node_type == 'url':
        u = node.get('url', '')
        if u and not u.lower().startswith('javascript:'):
            urls.append(u)
    elif node_type == 'folder':
        for child in node.get('children', []):
            collect_all_urls(child, urls)

def find_quick_nodes(node, quick_nodes):
    """在树中寻找所有名为 'quick' 的文件夹节点"""
    if node.get('type') == 'folder':
        if node.get('name', '').strip().lower() == 'quick':
            quick_nodes.append(node)
        else:
            for child in node.get('children', []):
                find_quick_nodes(child, quick_nodes)

def build_window_groups(quick_nodes):
    """
    根据 quick 结构拆分独立窗口组：
    1. quick 根目录直属网址归为一个独立窗口
    2. quick 下每个直接子文件夹分别归为一个独立窗口
    返回: list of (group_name, urls_list)
    """
    direct_urls = []
    folder_groups = []

    seen_direct = set()
    seen_folder_guids = set()

    for q_node in quick_nodes:
        for child in q_node.get('children', []):
            c_type = child.get('type')
            c_guid = child.get('guid') or child.get('id') or f"{c_type}_{child.get('name')}"

            if c_type == 'url':
                u = child.get('url', '').strip()
                if u and not u.lower().startswith('javascript:'):
                    if u not in seen_direct:
                        seen_direct.add(u)
                        direct_urls.append(u)
            elif c_type == 'folder':
                # 依据 guid 去重，防止同一子文件夹被跨源重复计数
                if c_guid in seen_folder_guids:
                    continue
                seen_folder_guids.add(c_guid)

                f_name = child.get('name', '未命名文件夹').strip()
                child_urls = []
                collect_all_urls(child, child_urls)

                # 保持顺序并去重
                seen_u = set()
                dedup_urls = [cu for cu in child_urls if not (cu in seen_u or seen_u.add(cu))]
                if dedup_urls:
                    folder_groups.append((f_name, dedup_urls))

    groups = []
    if direct_urls:
        groups.append(('直属书签', direct_urls))
    for f_name, f_urls in folder_groups:
        groups.append((f_name, f_urls))

    return groups

def load_and_merge_roots(sources):
    """
    按修改时间降序读取文件，优先采信最新文件，利用 guid/id 全局去重，
    彻底杜绝移出文件夹后从旧文件中再次被读取的问题。
    """
    sources.sort(key=lambda p: os.path.getmtime(p), reverse=True)

    merged_roots = {
        'bookmark_bar': {'children': [], 'type': 'folder', 'name': '书签栏'},
        'other': {'children': [], 'type': 'folder', 'name': '其他书签'},
        'synced': {'children': [], 'type': 'folder', 'name': '移动设备书签'}
    }
    seen_guids = set()

    def filter_dedup(node):
        guid = node.get('guid') or node.get('id') or f"{node.get('type')}_{node.get('name')}_{node.get('url', '')}"
        if guid in seen_guids:
            return None
        seen_guids.add(guid)

        node_type = node.get('type')
        if node_type == 'folder':
            cleaned_children = []
            for child in node.get('children', []):
                clean_child = filter_dedup(child)
                if clean_child is not None:
                    cleaned_children.append(clean_child)
            node_copy = dict(node)
            node_copy['children'] = cleaned_children
            return node_copy
        return node

    for path in sources:
        try:
            mtime_str = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(os.path.getmtime(path)))
            print(f"解析书签源: {os.path.basename(path)} (更新时间: {mtime_str})")
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            roots = data.get('roots', {})
            for r_key, r_val in roots.items():
                if isinstance(r_val, dict) and 'children' in r_val:
                    if r_key not in merged_roots:
                        merged_roots[r_key] = {'children': [], 'type': 'folder', 'name': r_val.get('name', r_key)}
                    for child in r_val.get('children', []):
                        clean_child = filter_dedup(child)
                        if clean_child is not None:
                            merged_roots[r_key]['children'].append(clean_child)
        except Exception as e:
            print(f"读取 {os.path.basename(path)} 异常: {e}")

    return merged_roots

def is_chrome_running():
    """检测系统中是否已有 Chrome 进程"""
    try:
        output = subprocess.check_output(
            'tasklist /FI "IMAGENAME eq chrome.exe"',
            shell=True,
            text=True,
            stderr=subprocess.DEVNULL
        )
        return 'chrome.exe' in output.lower()
    except Exception:
        return False

def safe_exit(msg):
    print(msg)
    if sys.stdin and sys.stdin.isatty():
        input("\n按回车键退出...")
    sys.exit(1)

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    local_app_data = os.environ.get('LOCALAPPDATA', '')
    profile_dir = os.path.join(local_app_data, r'Google\Chrome\User Data\Default')

    dest_html = os.path.join(script_dir, "bookmarks.html")
    # 清理残留的旧版本缓存文件，防止旧数据干扰
    for old_cache in [os.path.join(script_dir, ".cache_groups.json"), os.path.join(script_dir, ".cache_meta.txt")]:
        if os.path.exists(old_cache):
            try:
                os.remove(old_cache)
            except Exception:
                pass

    local_file = os.path.join(profile_dir, "Bookmarks")
    account_file = os.path.join(profile_dir, "AccountBookmarks")

    sources = [p for p in [account_file, local_file] if os.path.isfile(p)]
    if not sources:
        safe_exit(f"【错误】在 {profile_dir} 未找到 Chrome 书签文件！")

    # 检测落盘时差提醒
    chrome_running = is_chrome_running()
    latest_mtime = max(os.path.getmtime(p) for p in sources)
    diff_sec = time.time() - latest_mtime
    if chrome_running and diff_sec > 5:
        print("【注意】Chrome 修改书签通常有 3~5 秒的磁盘缓冲延迟。若刚刚调整过书签，请确保 Chrome 已写入。")

    # 直接实时解析书签，彻底避免伪缓存不失效的 bug
    merged_roots = load_and_merge_roots(sources)

    quick_nodes = []
    for r_val in merged_roots.values():
        find_quick_nodes(r_val, quick_nodes)

    url_groups = build_window_groups(quick_nodes)
    total_urls = sum(len(g[1]) for g in url_groups)

    if not total_urls:
        safe_exit("【提示】未在名为 'quick' 的文件夹中找到有效网址！")

    # 同步生成 bookmarks.html 备份
    html_lines = [
        "<!DOCTYPE NETSCAPE-Bookmark-file-1>",
        "<!-- This is an automatically generated file. -->",
        '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
        "<TITLE>Bookmarks</TITLE>",
        "<H1>Bookmarks</H1>",
        "<DL><p>"
    ]
    for key, title in [('bookmark_bar', '书签栏'), ('other', '其他书签'), ('synced', '移动设备书签')]:
        if key in merged_roots:
            folder = merged_roots[key]
            folder['name'] = title
            html_lines.extend(node_to_html(folder, indent=4))
    html_lines.append("</DL><p>")

    try:
        with open(dest_html, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html_lines))
    except Exception as e:
        print(f"【提示】HTML 写入失败: {e}")

    # 定位 Chrome 启动路径
    chrome_paths = [
        r'C:\Program Files\Google\Chrome\Application\chrome.exe',
        r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
        os.path.join(local_app_data, r'Google\Chrome\Application\chrome.exe')
    ]
    chrome_path = next((p for p in chrome_paths if os.path.exists(p)), None)
    if not chrome_path:
        safe_exit("【错误】未找到 Chrome 浏览器安装路径！")

    print(f"\n准备就绪，共计提取到 {len(url_groups)} 个独立窗口（共 {total_urls} 个网址）：")
    for i, (name, urls) in enumerate(url_groups):
        print(f"  - 窗口 {i + 1}「{name}」: {len(urls)} 个网址")

    print("\n正在启动窗口...")
    for i, (name, urls) in enumerate(url_groups):
        try:
            subprocess.Popen([chrome_path, '--new-window'] + urls)
            print(f"已拉起窗口 {i + 1}「{name}」")
        except Exception as e:
            print(f"【警告】打开第 {i + 1} 个窗口失败: {e}")
            continue

        if i < len(url_groups) - 1:
            # 冷启动首个窗口需要额外给 Chrome 进程预留初始化时间，热启动保持 0.8s 足够保证窗口解耦
            wait_time = 1.8 if (not chrome_running and i == 0) else 0.8
            time.sleep(wait_time)

if __name__ == '__main__':
    main()