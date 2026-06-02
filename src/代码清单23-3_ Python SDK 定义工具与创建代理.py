
from claude_code_sdk import Agent, tool
import os

# 定义工具：读取文件
@tool
def read_file(path: str) -> str:
    """读取指定路径的文件内容并返回完整文本。

    参数：
        path: 文件的绝对路径或相对路径
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"错误：文件不存在 ({path})"
    except Exception as e:
        return f"读取失败：{e}"

# 定义工具：列出目录
@tool
def list_files(directory: str = ".") -> str:
    """列出指定目录下的所有文件和子目录。

    参数：
        directory: 目录路径，默认为当前目录
    """
    entries = os.listdir(directory)
    return "\n".join(entries)

# 创建代理
agent = Agent(
    model="claude-sonnet-4-6",  # 2026-W17 版本锁定
    tools=[read_file, list_files],
    system_prompt="你是一个代码审查助手。你可以读取文件和列出目录内容。当用户请你审查代码时，先列出文件结构，再读取关键文件，最后给出审查意见。",
    max_turns=10
)

# 运行代理
result = agent.run("审查当前目录下的 Python 代码，检查是否有明显的 bug")
print(result.output)