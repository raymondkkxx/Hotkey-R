import os
import traceback
from pathlib import Path


def add_gitkeep(root_dir: Path) -> tuple[list[Path], list[str], int]:
    created_files: list[Path] = []
    errors: list[str] = []
    scanned_dirs = 0

    def on_walk_error(exc: OSError) -> None:
        msg = f"无法访问目录: {exc}"
        errors.append(msg)
        print(f"[跳过] {msg}")

    for current_root, dirnames, filenames in os.walk(root_dir, onerror=on_walk_error):
        scanned_dirs += 1

        # 既无子目录也无文件时，才是层级最低的空文件夹
        if not dirnames and not filenames:
            gitkeep_path = Path(current_root) / ".gitkeep"
            try:
                gitkeep_path.touch(exist_ok=True)
                created_files.append(gitkeep_path)
                print(f"[已创建] {gitkeep_path.relative_to(root_dir)}")
            except OSError as exc:
                msg = f"无法创建 {gitkeep_path}: {exc}"
                errors.append(msg)
                print(f"[失败] {msg}")

        # 判空之后再跳过 .git，避免进入 Git 元数据目录，也避免误判只含 .git 的目录
        if ".git" in dirnames:
            dirnames.remove(".git")

    return created_files, errors, scanned_dirs


def wait_for_exit() -> None:
    try:
        input("\n运行结束，按回车键退出...")
    except (EOFError, KeyboardInterrupt):
        pass


def main() -> None:
    base_dir = Path(__file__).resolve().parent

    print("=" * 50)
    print("开始扫描最底层空文件夹并生成 .gitkeep")
    print(f"扫描目录: {base_dir}")
    print("=" * 50)

    created, errors, scanned_dirs = add_gitkeep(base_dir)

    print("\n" + "=" * 50)
    print("执行结果汇总")
    print("=" * 50)
    print(f"共扫描目录数: {scanned_dirs}")
    print(f"新建 .gitkeep 数量: {len(created)}")
    print(f"跳过/失败数量: {len(errors)}")

    if created:
        print("\n已创建 .gitkeep 的完整位置:")
        for index, path in enumerate(created, start=1):
            print(f"  {index}. {path}")
    else:
        print("\n本次未发现需要生成 .gitkeep 的最底层空文件夹。")

    if errors:
        print("\n异常详情:")
        for index, msg in enumerate(errors, start=1):
            print(f"  {index}. {msg}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[已中断] 用户手动停止运行。")
    except Exception:
        print("\n[严重错误] 脚本运行期间发生未预期的异常:")
        traceback.print_exc()
    finally:
        wait_for_exit()