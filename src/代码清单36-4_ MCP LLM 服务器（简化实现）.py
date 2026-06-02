
# 文件：mcp_llm_server.py
# 这是一个简化版的 MCP 服务器，提供 text_generate 工具

from http.server import HTTPServer, BaseHTTPRequestHandler
import json

def generate_text(prompt: str, model: str = "claude-sonnet") -> str:
    """
    实际项目中，这里调用 Anthropic SDK 或其他 LLM API。
    本示例用简化逻辑模拟返回值。
    """
    # 真实实现示例（需要 anthropic 包）：
    # import anthropic
    # client = anthropic.Anthropic()
    # message = client.messages.create(
    #     model=model,
    #     max_tokens=200,
    #     messages=[{"role": "user", "content": prompt}],
    # )
    # return message.content[0].text
    return f"[动态文本] {prompt[:30]}..."  # 模拟返回


class MCPLLMServerHandler(BaseHTTPRequestHandler):
    """简化版 MCP 服务器 HTTP 处理器"""

    TOOLS = [
        {
            "name": "text_generate",
            "description": "调用 LLM 生成文本",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "prompt": {"type": "string"},
                    "model": {
                        "type": "string",
                        "default": "claude-sonnet",
                    },
                },
                "required": ["prompt"],
            },
        }
    ]

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length))
        tool_name = body.get("tool")

        if tool_name == "text_generate":
            prompt = body["arguments"]["prompt"]
            model = body["arguments"].get("model", "claude-sonnet")
            result = generate_text(prompt, model)
            self._respond({"content": result})
        else:
            self._respond({"error": f"unknown tool: {tool_name}"}, 404)

    def _respond(self, data: dict, code: int = 200):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode())


def run_server(port: int = 8765):
    server = HTTPServer(("127.0.0.1", port), MCPLLMServerHandler)
    print(f"MCP LLM 服务器启动于 http://127.0.0.1:{port}")
    server.serve_forever()