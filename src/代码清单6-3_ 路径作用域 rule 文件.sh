mkdir -p .claude/rules
cat > .claude/rules/api.md <<'EOF'
---
paths:
  - "src/api/**/*.ts"
---

# API 层规范
- handler 函数签名必须是 async (req, reply) => Result<T, AppError>
- 输入验证用 zod schema，放在同目录 *.schema.ts
- 永远不要在 handler 直接调 prisma，要走 service 层
EOF