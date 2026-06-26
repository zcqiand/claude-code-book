
from claude_code_sdk import Agent, CostTracker

def on_turn_end(summary):
    """每轮结束时的成本回调。"""
    print(
        f"第 {summary.turn} 轮完成，"
        f"本轮 ${summary.turn_cost:.4f}，"
        f"累计 ${summary.total_cost:.4f}"
    )
    # 如果单轮成本异常高，主动报警
    if summary.turn_cost > 0.10:
        print(f"警告：第 {summary.turn} 轮成本异常！检查工具返回数据量。")

tracker = CostTracker(
    model="claude-sonnet-4-6",
    budget_limit=1.00,
    on_turn_end=on_turn_end,
)