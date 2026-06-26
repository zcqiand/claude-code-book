
# 1. 创建目录结构
mkdir -p .github/workflows scripts

# 2. 把代码清单 26-1 的内容保存为
#    .github/workflows/claude-review.yml

# 3. 把代码清单 26-2 的内容保存为
#    scripts/ci_review.py

# 4. 提交并推送
git add .github/ scripts/
git commit -m "ci: 添加 Claude Code 审查工作流"
git push origin main

# 5. 创建一个特性分支并提交变更，然后开 PR
git checkout -b feature/test-review
echo "# test" >> README.md
git add . && git commit -m "测试审查工作流"
git push origin feature/test-review
# 在 GitHub 上创建 Pull Request