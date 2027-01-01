# -*- coding: utf-8 -*-
"""
CodeContext 主窗口模块化包:
- window_chrome: 无边框边缘缩放、拖动移动、双击最大化与 Win32 置顶切换
- drag_drop: Qt OLE 多格式拖放与管理员模式 WM_DROPFILES 原生过滤器
- ui_builder: 界面控件装配与双主题 QSS 应用
- pack_actions: 导入、目录切换、批量勾选、打包、剪贴板文件复制与定位
- window: CodePackMainWindow 主窗口协调器
"""

from widgets.main_Windows.window import CodePackMainWindow

__all__ = ["CodePackMainWindow"]