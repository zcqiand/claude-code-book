
from claude_code_sdk import Agent, tool
from typing import Optional
import json
import subprocess

@tool
def search_code(
    pattern: str,
    file_type: str = "py",
    max_results: int = 20,
    case_sensitive: bool = False
) -> str:
    """在当前项目中搜索代码模式。

    使用 ripgrep 语法搜索文件内容，返回匹配的文件名和行号。

    参数：
        pattern: 搜索模式，支持正则表达式
        file_type: 文件类型过滤，可选值为 py、ts、js、go、java、all
        max_results: 最大返回结果数，默认20
        case_sensitive: 是否区分大小写，默认不区分
    """
    # 参数校验：file_type 必须在允许范围内
    allowed_types = ["py", "ts", "js", "go", "java", "all"]
    if file_type not in allowed_types:
        return f"错误：file_type 必须是 {', '.join(allowed_types)} 之一，收到 {file_type}"

    try:
        cmd = ["rg", "--json", "-n"]
        if not case_sensitive:
            cmd.append("-i")
        cmd.extend(["--max-count", str(max_results)])
        if file_type != "all":
            cmd.extend(["--type", file_type])
        cmd.append(pattern)

        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            return result.stdout[:3000]  # 截断防止过长
        return f"未找到匹配结果"
    except subprocess.TimeoutExpired:
        return "搜索超时（10秒），请缩小搜索范围"
    except FileNotFoundError:
        return "ripgrep 未安装，请先运行：pip install rg"
    except Exception as e:
        return f"搜索失败：{e}"

# 创建代理
agent = Agent(
    model="claude-sonnet-4-6",  # 2026-W17 版本锁定
    tools=[search_code],
    system_prompt="你是一个代码搜索助手。根据用户描述的功能需求，搜索项目代码并定位相关实现。",
    max_turns=5
)

result = agent.run("找出项目中所有处理用户认证的函数")
print(result.output)