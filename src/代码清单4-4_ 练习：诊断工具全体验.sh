# 步骤 1：跑一次完整的自检
claude doctor

# 步骤 2：启动会话，查看当前状态
claude
# 在 REPL 中输入
/status
/cost
/memory

# 步骤 3：故意触发一个错误
# 在 REPL 中输入
!ping -c 1 downloads.claude.ai
# 确认网络连通性