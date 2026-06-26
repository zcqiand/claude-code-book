# 步骤 1：启动会话，让 Claude 做一个修改
claude
# 告诉 Claude：给 README.md 加一行 "Hello from Claude"
# 确认修改（按 y）

# 步骤 2：用 /rewind 回滚
/rewind
# 选择最近的检查点，选 "Restore code & chat"
# 确认 README.md 恢复了原状

# 步骤 3：退出会话，用 -c 续接
exit
claude -c
# 确认会话恢复，问 Claude "我刚才做了什么"

# 步骤 4：查看历史会话
exit
claude -r
# 从列表中选择一个之前的会话恢复