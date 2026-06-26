
# 反例：手动实现代理循环
import anthropic

client = anthropic.Anthropic()
messages = [{"role": "user", "content": "读取 config.yaml 并检查端口是否在安全范围内"}]

while True:
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        tools=[{
            "name": "read_file",
            "description": "读取文件内容",
            "input_schema": {
                "type": "object",
                "properties": {"path": {"type": "string"}},
                "required": ["path"]
            }
        }],
        messages=messages
    )
    # 手动检查停止原因
    if response.stop_reason == "end_turn":
        print(response.content[0].text)
        break
    # 手动提取工具调用、执行、拼回消息列表
    # ... 还要处理多轮、超时、错误 ...