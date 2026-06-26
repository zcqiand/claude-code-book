
from claude_code_sdk import Agent, tool, CostTracker

@tool
def search_files(pattern: str) -> str:
    """搜索匹配模式的文件。"""
    import glob
    matches = glob.glob(pattern, recursive=True)
    return "\n".join(matches) if matches else "没有找到匹配的文件"

# 创建 CostTracker
tracker = CostTracker(
    model="claude-sonnet-4-6",   # 指定模型，确定定价
    budget_limit=0.50,           # 设置单次运行预算上限（美元）
)

agent = Agent(
    model="claude-sonnet-4-6",
    tools=[search_files],
    system_prompt="你是一个代码搜索助手。",
    max_turns=8,
    cost_tracker=tracker,
)

result = agent.run("搜索项目中所有的 TODO 注释并汇总")

# 获取成本明细
summary = tracker.get_summary()
print(f"总轮次: {summary.total_turns}")
print(f"输入 token: {summary.total_input_tokens:,}")
print(f"输出 token: {summary.total_output_tokens:,}")
print(f"总成本: ${summary.total_cost:.4f}")
print(f"平均每轮: ${summary.avg_cost_per_turn:.4f}")