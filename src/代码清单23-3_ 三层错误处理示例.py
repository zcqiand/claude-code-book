from claude_code_sdk import Agent, tool
import httpx
import asyncio

@tool(timeout=15)  # 工具级超时：15秒
def fetch_api(url: str) -> str:
    """调用外部 API 获取数据。"""
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()
        return response.text[:5000]  # 截断防止过长
    except httpx.TimeoutException:
        return "请求超时（10秒），请检查 URL 或稍后重试"
    except httpx.HTTPStatusError as e:
        return f"HTTP 错误：{e.response.status_code}"
    except Exception as e:
        return f"请求失败：{e}"

# 创建带重试配置的代理
agent = Agent(
    model="claude-sonnet-4-6",
    tools=[fetch_api],
    system_prompt="你是一个数据查询助手。",
    max_turns=5,
    max_retries=3  # API 层重试：最多3次
)

try:
    result = agent.run("查询 https://api.example.com/status 的状态")
    print(result.output)
except Exception as e:
    # 网络层或 API 层重试耗尽后的兜底处理
    print(f"代理执行失败：{e}")