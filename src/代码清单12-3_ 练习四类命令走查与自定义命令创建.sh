
# 步骤 1：四类命令各跑一遍
claude
# 在 REPL 中依次输入
/status        # 调试类：我是谁？什么模型？什么目录？
/cost          # 会话类：花了多少钱？
/permissions   # 配置类：当前什么权限模式？
/memory        # 记忆类：加载了哪些 CLAUDE.md？

# 步骤 2：创建项目级命令目录
mkdir -p .claude/commands

# 步骤 3：创建一个自定义命令
# 手动创建 .claude/commands/review.md
# 内容参考代码清单 12-2 的格式

# 步骤 4：验证命令可见
# 在新会话中输入
/help
# 确认 /review 出现在列表中

# 步骤 5：调用并测试
/review src/utils.py