
# GitHub Actions 中（在 .github/workflows/review.yml 中）
# env:
#   ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}

# GitLab CI 中（在 Settings > CI/CD > Variables 中）
# 添加 ANTHROPIC_API_KEY 变量，标记为 Masked

# 通用方式：在运行脚本前确保环境变量已设置
python ci_review.py