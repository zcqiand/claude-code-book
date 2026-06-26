
import time
from claude_code_sdk import Agent, tool

@tool
def read_file(path: str) -> str:
    """读取文件内容。"""
    start = time.time()          # 手动计时
    with open(path, "r") as f:
        content = f.read()
    print(f"read_file 耗时: {time.time() - start:.2f}s")  # 到处加 print
    return content

agent = Agent(model="claude-sonnet-4-6", tools=[read_file])

t0 = time.time()                 # 又一个手动计时
result = agent.run("检查 config.yaml")
print(f"总耗时: {time.time() - t0:.2f}s")  # 打印散落在各处