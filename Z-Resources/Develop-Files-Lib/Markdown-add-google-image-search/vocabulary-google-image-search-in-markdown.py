import os
import sys
import re
import urllib.parse
from pathlib import Path

# Windows 原生按键监听与弹窗依赖（均为 Python 标准库，无需 pip 安装）
import msvcrt
import tkinter as tk
from tkinter import filedialog

# ================= 自定义配置 =================
# 文字颜色（16进制色值）：
#   #1a73e8 -> 经典 Google 蓝
#   #0969da -> GitHub 优雅蓝
#   #008080 -> 柔和深青色
FONT_COLOR = "#1a73e8"
# =============================================


def get_target_file() -> Path | None:
    current_dir = Path.cwd()
    md_files = [
        f for f in current_dir.glob("*.md")
        if not f.stem.endswith("-enhanced")
    ]

    print("=" * 60)
    print("  Markdown 词库高亮 & Google Image 搜索增强工具")
    print("=" * 60)

    if not md_files:
        print("[提示] 当前目录下未发现 .md 文件。")
        print(" -> 请按 [Tab] 打开文件资源管理器选择，或按 [Esc] 退出...")
    elif len(md_files) == 1:
        default_file = md_files[0]
        print(f"当前目录找到唯一文件: {default_file.name}")
        print(" -> 按 [Enter] 直接处理此文件")
        print(" -> 按 [Tab]   打开文件资源管理器手动挑选")
        print(" -> 按 [Esc]   退出")
    else:
        print("当前目录发现多个 Markdown 文件:")
        for idx, f in enumerate(md_files, 1):
            print(f"  [{idx}] {f.name}")
        default_file = md_files[0]
        print(f"\n -> 按 [Enter] 默认处理 [1] {default_file.name}")
        print(f" -> 输入数字 [1-{len(md_files)}] 快速选择对应文件")
        print(" -> 按 [Tab]   打开文件资源管理器手动挑选")
        print(" -> 按 [Esc]   退出")

    num_buffer = ""
    while True:
        key = msvcrt.getwch()

        if key in ('\r', '\n'):  # Enter 键
            if num_buffer:
                idx = int(num_buffer) - 1
                if 0 <= idx < len(md_files):
                    return md_files[idx]
            if md_files:
                return md_files[0]

        elif key == '\t':  # Tab 键调出文件管理器
            print("\n[弹窗] 正在打开文件资源管理器...")
            root = tk.Tk()
            root.withdraw()
            root.attributes('-topmost', True)
            selected = filedialog.askopenfilename(
                initialdir=str(current_dir),
                title="选择要增强的 Markdown 文件",
                filetypes=[("Markdown 文件", "*.md"), ("所有文件", "*.*")]
            )
            root.destroy()
            if selected:
                return Path(selected)
            print("[取消] 未选择任何文件，请重新按键：")

        elif key == '\x1b':  # Esc 退出
            print("\n已退出。")
            return None

        elif key.isdigit() and md_files and len(md_files) > 1:
            num_buffer += key
            val = int(num_buffer)
            if 1 <= val <= len(md_files):
                print(f"\n已选择: [{val}] {md_files[val - 1].name}")
                return md_files[val - 1]
            else:
                num_buffer = ""


def is_separator_row(cells: list[str]) -> bool:
    """判断是否为表格对齐线行，例如 | :--- | :--- |"""
    return all(re.match(r"^[:\s\-]+$", c) and "-" in c for c in cells if c)


def process_markdown(input_path: Path) -> Path:
    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    output_lines = []
    target_col_indices = set()
    in_table = False

    for line in lines:
        stripped = line.strip()

        # 遇到非表格行，重置表格状态
        if not (stripped.startswith("|") and stripped.endswith("|")):
            in_table = False
            target_col_indices.clear()
            output_lines.append(line)
            continue

        raw_parts = line.rstrip("\r\n").split("|")
        inner_cells = raw_parts[1:-1]
        cleaned_cells = [c.strip() for c in inner_cells]

        # 识别表头行（匹配“语料”与“Collocations”）
        is_header = any("语料" in c for c in cleaned_cells) or any(
            "collocation" in c.lower() for c in cleaned_cells
        )

        if is_header and not in_table:
            in_table = True
            target_col_indices.clear()
            for idx, cell_text in enumerate(cleaned_cells):
                lower_text = cell_text.lower()
                if "语料" in cell_text or "collocation" in lower_text:
                    target_col_indices.add(idx)
            output_lines.append(line)
            continue

        # 跳过表头对齐线
        if is_separator_row(cleaned_cells):
            output_lines.append(line)
            continue

        # 渲染目标列的数据行
        if in_table and target_col_indices:
            new_cells = []
            for idx, cell_content in enumerate(inner_cells):
                raw_text = cell_content.strip()

                # 幂等防护：跳过已经包含链接处理的单元格
                already_processed = (
                    raw_text.startswith("<a") or 
                    raw_text.startswith("<mark") or
                    (raw_text.startswith("[") and "](" in raw_text)
                )

                if idx in target_col_indices and raw_text and not already_processed:
                    encoded_query = urllib.parse.quote_plus(raw_text)
                    url = f"https://www.google.com/search?udm=2&q={encoded_query}"
                    
                    # 仅保留纯文字颜色与超链接，去除黄色背景和多余标签
                    formatted_content = f' <a href="{url}" style="color: {FONT_COLOR};">{raw_text}</a> '
                    new_cells.append(formatted_content)
                else:
                    new_cells.append(cell_content)

            reconstructed_line = "|" + "|".join(new_cells) + "|\n"
            output_lines.append(reconstructed_line)
        else:
            output_lines.append(line)

    output_path = input_path.with_name(f"{input_path.stem}-enhanced{input_path.suffix}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.writelines(output_lines)

    return output_path


def main():
    target_file = get_target_file()
    if not target_file:
        return

    print(f"\n正在处理文件: {target_file.name} ...")
    output_path = process_markdown(target_file)
    print(f"处理完成！生成新文件: {output_path.name}")

    print("正在调起系统默认 Markdown 编辑器打开...")
    try:
        os.startfile(str(output_path))
    except Exception as e:
        print(f"自动打开失败 ({e})，请手动打开: {output_path}")


if __name__ == "__main__":
    main()