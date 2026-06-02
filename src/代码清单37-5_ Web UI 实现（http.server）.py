
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import json

class WebUI(GameUI):
    """Web UI：通过 HTTP 提供游戏交互"""

    def __init__(self):
        self._messages: list[str] = []
        self._pending_input: str | None = None

    def display(self, message: str) -> None:
        self._messages.append(message)

    def get_input(self, prompt: str = "> ") -> str:
        # Web 模式下，输入由 HTTP 请求带入
        while self._pending_input is None:
            pass  # 等待 HTTP handler 注入输入
        user_input = self._pending_input
        self._pending_input = None
        return user_input

    def clear(self) -> None:
        self._messages.clear()

    def get_output(self) -> str:
        """获取所有待显示消息（供 HTTP handler 读取）"""
        output = "\n".join(self._messages)
        return output

    def inject_input(self, text: str) -> None:
        """注入玩家输入（由 HTTP handler 调用）"""
        self._pending_input = text