"""
test_gui_demo.py - 运行单元测试并通过 GUI 弹窗展示反馈结果
基于 Python 标准库 unittest 与 tkinter，跨平台且开箱即用。
"""

import io
import time
import unittest
import tkinter as tk
from tkinter import messagebox


# ==========================================
# 1. 待测试的目标函数
# ==========================================
def calculate_discount(price: float, discount: float) -> float:
    """计算折后价格"""
    if not (0 <= discount <= 1):
        raise ValueError("折扣率必须在 0 到 1 之间")
    return round(price * discount, 2)


def validate_username(username: str) -> bool:
    """校验用户名：长度需为 3-12 位且仅含字母和数字"""
    return username.isalnum() and 3 <= len(username) <= 12


# ==========================================
# 2. 测试用例套件
# ==========================================
class TestDemoSuite(unittest.TestCase):
    def test_discount_success(self):
        """测试折扣计算"""
        self.assertEqual(calculate_discount(100.0, 0.85), 85.0)
        self.assertEqual(calculate_discount(200.0, 0.5), 100.0)

    def test_discount_invalid_rate(self):
        """测试异常边界拦截"""
        with self.assertRaises(ValueError):
            calculate_discount(100.0, 1.2)

    def test_username_rule(self):
        """测试用户名规则校验"""
        self.assertTrue(validate_username("devUser99"))
        self.assertFalse(validate_username("ab"))           # 长度不足
        self.assertFalse(validate_username("user@123"))     # 包含非法字符


# ==========================================
# 3. 弹窗反馈核心逻辑
# ==========================================
def show_popup_feedback(is_success: bool, total: int, failures: int, errors: int, duration: float, log_text: str):
    """创建并显示系统消息弹窗"""
    # 初始化 Tkinter 并隐藏主窗口背景
    root = tk.Tk()
    root.withdraw()
    
    # 强制将弹窗置于最顶层，防止被终端或编辑器遮挡
    root.attributes("-topmost", True)

    time_str = f"{duration:.3f} 秒"

    if is_success:
        title = "测试报告 - 全部通过 ✅"
        message = (
            f"所有测试用例已顺利通过！\n\n"
            f"• 运行用例总数: {total}\n"
            f"• 失败用例数: 0\n"
            f"• 异常错误数: 0\n"
            f"• 执行耗时: {time_str}"
        )
        messagebox.showinfo(title, message)
    else:
        title = "测试报告 - 发现未通过项 ❌"
        # 截取前 400 字符避免弹窗内容过长变形
        brief_log = log_text[:400] + ("..." if len(log_text) > 400 else "")
        message = (
            f"测试未全部通过，请检查代码！\n\n"
            f"• 运行用例总数: {total}\n"
            f"• 失败用例数: {failures}\n"
            f"• 异常错误数: {errors}\n"
            f"• 执行耗时: {time_str}\n\n"
            f"详细摘要:\n{brief_log}"
        )
        messagebox.showerror(title, message)

    root.destroy()


# ==========================================
# 4. 入口与结果捕获
# ==========================================
if __name__ == "__main__":
    start_time = time.time()

    # 将用例装载进 Runner，并将控制台输出重定向至内存流以便弹窗引用
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDemoSuite)
    log_stream = io.StringIO()
    runner = unittest.TextTestRunner(stream=log_stream, verbosity=2)

    result = runner.run(suite)
    elapsed = time.time() - start_time
    full_output = log_stream.getvalue()

    # 终端保持输出
    print(full_output)

    # 触发 GUI 弹窗展示
    show_popup_feedback(
        is_success=result.wasSuccessful(),
        total=result.testsRun,
        failures=len(result.failures),
        errors=len(result.errors),
        duration=elapsed,
        log_text=full_output
    )