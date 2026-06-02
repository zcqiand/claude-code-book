
import sys
import os
from pathlib import Path

def resource_path(relative_path: str) -> str:
    """获取资源文件的绝对路径（兼容 PyInstaller 打包）"""
    if hasattr(sys, '_MEIPASS'):
        # PyInstaller 打包后的临时目录
        return os.path.join(sys._MEIPASS, relative_path)
    # 开发环境
    return os.path.join(os.path.dirname(__file__), relative_path)

# 使用示例
game_map.load_from_file(resource_path("data/rooms.json"))