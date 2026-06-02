
from claude_code_sdk import Agent

agent = Agent(
    model="claude-sonnet-4-6",
    base_url="https://llm-gateway.internal.yourcompany.com/v1",
    api_key=os.environ.get("LLM_GATEWAY_KEY"),  # 网关专用密钥
    tools=[],
    system_prompt="你是一个助手。"
)

# SDK 的调用方式完全不变——网关对 SDK 透明
result = agent.run("帮我检查这段代码的安全性")