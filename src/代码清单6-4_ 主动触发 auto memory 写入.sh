# 在 Claude Code 会话中直接说
# "记住：这个项目用 pnpm 不用 npm，数据库迁移用 prisma"
# Claude 会：
#   1. 把这条规则写进 ~/.claude/projects/<proj>/memory/
#   2. 告诉你 "Saved to auto memory"

# 验证写入
ls ~/.claude/projects/*/memory/
# 你会看到 MEMORY.md 和主题文件