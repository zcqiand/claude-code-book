mkdir text-adventure-rpg && cd text-adventure-rpg
git init && git add -A && git commit -m "chore: empty repo init"
# （我和 Claude Code 按 CLAUDE.md 填充 src/、pyproject.toml、CLAUDE.md）
pip install -e . && text-full-rpg <<< "1"
# 预期：屏幕打印职业菜单 + 进入 forest 场景