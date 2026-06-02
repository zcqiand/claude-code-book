
# 运行代理后，打印每一轮的决策记录
result = agent.run("审查当前目录下的 Python 代码")

# 打印最终输出
print("=== 最终输出 ===")
print(result.output)

# 打印每轮决策
print("\n=== 代理循环详情 ===")
for i, turn in enumerate(result.turns, 1):
    if turn.get("tool_calls"):
        for tc in turn["tool_calls"]:
            print(f"  第{i}轮：调用工具 {tc['name']}，参数：{tc['input']}")
    elif turn.get("text"):
        print(f"  第{i}轮：模型输出文本（{len(turn['text'])}字）")

# 打印 token 用量
print(f"\n=== Token 用量 ===")
print(f"  输入：{result.usage.input_tokens}")
print(f"  输出：{result.usage.output_tokens}")