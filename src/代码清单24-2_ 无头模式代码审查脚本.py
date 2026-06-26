
from claude_code_sdk import Agent, tool
import subprocess
import json
import sys

@tool
def git_diff(target_branch: str = "main") -> str:
    """获取当前分支与目标分支的代码差异。"""
    try:
        result = subprocess.run(
            ["git", "diff", target_branch, "--stat"],
            capture_output=True, text=True, timeout=30
        )
        return result.stdout[:5000]
    except Exception as e:
        return f"获取差异失败：{e}"

@tool
def read_file(path: str) -> str:
    """读取文件内容。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"读取失败：{e}"

def run_code_review():
    """CI 环境中的无头代码审查。"""
    agent = Agent(
        model="claude-sonnet-4-6",
        tools=[git_diff, read_file],
        system_prompt=(
            "你是代码审查助手。审查流程："
            "1. 先用 git_diff 查看变更概览 "
            "2. 用 read_file 读取变更涉及的关键文件 "
            "3. 输出审查意见，包括潜在问题和改进建议。"
            "只关注安全漏洞、逻辑错误和性能问题，忽略代码风格。"
        ),
        max_turns=8
    )

    try:
        result = agent.run("审查当前分支相对于 main 的代码变更")
        print(result.output)

        # 退出码：如果代理提到严重问题，返回非零
        if "严重" in result.output or "安全漏洞" in result.output:
            sys.exit(1)
        sys.exit(0)
    except Exception as e:
        print(f"审查失败：{e}")
        sys.exit(2)

if __name__ == "__main__":
    run_code_review()