# 步骤 1：在任意项目里生成 CLAUDE.md
cd ~/code/my-project
claude
# 在 REPL 中输入
/init

# 步骤 2：审阅并补充 CLAUDE.md
# 打开 ./CLAUDE.md，补上你项目的编码规范和常见坑

# 步骤 3：查看当前加载的记忆
/memory

# 步骤 4：让 Claude 记住一条偏好
# 在 REPL 中告诉 Claude：
# "记住：这个项目测试要用 vitest 不是 jest"

# 步骤 5：验证 auto memory 写入
# 退出会话重新进入，问 Claude 用什么测试框架
# 它应该回答 vitest