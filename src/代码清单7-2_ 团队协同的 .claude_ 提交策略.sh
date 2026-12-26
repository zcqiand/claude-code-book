# 1. 确保 .gitignore 排除本地文件
cat >> .gitignore <<'EOF'

# Claude Code 本地配置（不上 git）
.claude/settings.local.json
.claude/CLAUDE.local.md
.claude/agent-memory-local/
EOF

# 2. 提交团队共享配置
git add .claude/settings.json \
        .claude/CLAUDE.md \
        .claude/rules/ \
        .claude/skills/ \
        .claude/agents/ \
        .gitignore
git commit -m "chore: 初始化 Claude Code 项目配置"

# 验证提交内容
git log -1 --stat

# 3. 验证 local 文件确实被忽略
git check-ignore -v .claude/settings.local.json