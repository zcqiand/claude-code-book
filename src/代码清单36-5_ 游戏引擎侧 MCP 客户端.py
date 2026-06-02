
import urllib.request
import json

class MCPNarrativeClient:
    """连接 MCP LLM 服务器的客户端"""

    def __init__(self, server_url: str = "http://127.0.0.1:8765"):
        self._url = server_url
        self._available = True  # 服务器是否可用

    def generate(self, prompt: str, model: str = "claude-sonnet") -> str:
        """调用 MCP 服务器的 text_generate 工具"""
        if not self._available:
            return ""  # 服务器不可用时返回空，触发降级

        payload = json.dumps({
            "tool": "text_generate",
            "arguments": {"prompt": prompt, "model": model},
        }).encode()

        req = urllib.request.Request(
            self._url,
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode())
                return data.get("content", "")
        except Exception as e:
            print(f"[MCP] LLM 服务不可用: {e}")
            self._available = False
            return ""  # 降级

    def check_available(self) -> bool:
        """检查 MCP 服务器是否在线"""
        try:
            req = urllib.request.Request(self._url, method="GET")
            with urllib.request.urlopen(req, timeout=3):
                self._available = True
        except Exception:
            self._available = False
        return self._available