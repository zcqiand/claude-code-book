import time

async def stream_with_timing():
    start = time.time()
    async for event in agent.run_stream("审查 main.py"):
        elapsed = time.time() - start
        if event.type == "text":
            print(f"[{elapsed:.1f}s] 文本输出")
        elif event.type == "tool_use":
            print(f"[{elapsed:.1f}s] 调用工具：{event.name}")
        elif event.type == "tool_result":
            print(f"[{elapsed:.1f}s] 工具返回")