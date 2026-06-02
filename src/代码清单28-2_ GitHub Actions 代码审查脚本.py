
import os
import subprocess
import sys
from claude_code_sdk import Agent, tool

@tool
def git_diff(target_branch: str = "main") -> str:
    """获取当前分支与目标分支的代码差异。"""
    try:
        result = subprocess.run(
            ["git", "diff", target_branch, "--", "*.py"],
            capture_output=True, text=True, timeout=30
        )
        return result.stdout[:8000]
    except Exception as e:
        return f"获取差异失败：{e}"

@tool
def read_file(path: str) -> str:
    """读取指定文件的内容。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()[:6000]
    except Exception as e:
        return f"读取失败：{e}"

def main():
    target = os.environ.get("TARGET_BRANCH", "main")
    pr_number = os.environ.get("PR_NUMBER", "unknown")

    agent = Agent(
        model="claude-sonnet-4-6",
        tools=[git_diff, read_file],
        system_prompt=(
            "你是代码审查助手。审查流程："
            "1. 先调用 git_diff 查看变更文件列表和差异 "
            "2. 对每个变更文件调用 read_file 读取完整内容 "
            "3. 输出 Markdown 格式的审查意见。"
            "关注：安全漏洞、逻辑错误、性能问题、测试缺失。"
            "如果代码没有问题，直接说明'未发现明显问题'。"
        ),
        max_turns=10
    )

    try:
        result = agent.run(
            f"审查 PR #{pr_number} 相对于 {target} 分支的代码变更"
        )
        # 写入审查结果供工作流后续步骤使用
        with open("review_output.md", "w", encoding="utf-8") as f:
            f.write(f"## Claude Code 审查结果\n\n")
            f.write(result.output)
        print("审查完成")
    except Exception as e:
        with open("review_output.md", "w", encoding="utf-8") as f:
            f.write(f"## 审查失败\n\n错误信息：{e}")
        sys.exit(1)

if __name__ == "__main__":
    main()