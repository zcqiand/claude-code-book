import asyncio
from claude_code_sdk import Agent, tool

@tool
def read_file(path: str) -> str:
    """读取文件内容。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"读取失败：{e}"

agent = Agent(
    model="claude-sonnet-4-6",  # 2026-W17 版本锁定
    tools=[read_file],
    system_prompt="你是一个代码审查助手。",
    max_turns=10
)

async def stream_review():
    """以流式方式运行代码审查代理。"""
    print("=== 开始审查 ===\n")
    async for event in agent.run_stream("审查 main.py 的代码质量"):
        if event.type == "text":
            # 实时输出文本片段
            print(event.content, end="", flush=True)
        elif event.type == "tool_use":
            print(f"\n[调用工具：{event.name}，参数：{event.input}]")
        elif event.type == "tool_result":
            print(f"[工具返回：{len(event.content)}字]")
    print("\n\n=== 审查完成 ===")

asyncio.run(stream_review())