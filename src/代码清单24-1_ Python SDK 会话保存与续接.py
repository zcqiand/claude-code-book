
from claude_code_sdk import Agent, tool
import json
import os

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

# 第一次运行
result1 = agent.run("读取 main.py 并检查入口函数")
print("=== 第一次运行结果 ===")
print(result1.output)

# 保存会话状态
session_state = agent.get_state()
with open("session_state.json", "w", encoding="utf-8") as f:
    json.dump(session_state, f, ensure_ascii=False)
print("\n[会话状态已保存]")

# --- 时间分隔：可能是几分钟后，甚至几天后 ---

# 恢复会话状态
with open("session_state.json", "r", encoding="utf-8") as f:
    saved_state = json.load(f)
agent.restore_state(saved_state)

# 续接对话：代理记得之前读过 main.py
result2 = agent.run("之前检查的那个文件，入口函数的参数校验是否完整？")
print("\n=== 续接运行结果 ===")
print(result2.output)