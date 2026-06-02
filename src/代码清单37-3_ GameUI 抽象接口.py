
from abc import ABC, abstractmethod

class GameUI(ABC):
    """游戏 UI 抽象接口"""

    @abstractmethod
    def display(self, message: str) -> None:
        """向玩家显示消息"""
        ...

    @abstractmethod
    def get_input(self, prompt: str = "> ") -> str:
        """获取玩家输入"""
        ...

    @abstractmethod
    def clear(self) -> None:
        """清空当前显示内容"""
        ...