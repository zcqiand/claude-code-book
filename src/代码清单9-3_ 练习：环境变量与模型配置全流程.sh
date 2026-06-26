
# 步骤 1：查看当前环境变量
claude
# 在 REPL 中输入
/env
# 记录 ANTHROPIC_MODEL 和 ANTHROPIC_API_KEY 的状态

# 步骤 2：切换模型并观察
/model sonnet
# 再切到 Opus 感受差异
/model opus

# 步骤 3：在 shell 里设置环境变量覆盖
exit
export ANTHROPIC_MODEL="claude-haiku-4-5"
claude
# 在 REPL 中输入 /env 确认 model 显示 haiku
# 证明 shell 变量覆盖了 settings.json

# 步骤 4：调整 effort 级别
/effort xhigh
# 执行一个需要分析的任务，观察推理深度
/effort low
# 同样的任务，对比输出质量差异