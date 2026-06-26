
from claude_code_sdk import Agent, tool

# 第一步：定义工具
@tool
def read_file(path: str) -> str:
    """读取文件内容"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# 第二步：创建代理
agent = Agent(
    model="claude-sonnet-4-6",
    tools=[read_file],
    system_prompt="你是一个代码审查助手，帮用户检查代码中的问题。"
)

# 第三步：运行代理
result = agent.run("读取 main.py 并检查是否有未处理的异常")
print(result.output)