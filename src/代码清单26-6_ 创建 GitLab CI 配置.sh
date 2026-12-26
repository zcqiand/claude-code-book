# 把代码清单 26-4 的内容保存为项目根目录的 .gitlab-ci.yml
# 确保 scripts/ci_review.py 也存在于项目中

git add .gitlab-ci.yml scripts/ci_review.py
git commit -m "ci: 添加 GitLab CI 审查流水线"
git push origin main

# 创建特性分支并提交变更，然后开 MR
git checkout -b feature/gitlab-review
echo "# gitlab test" >> README.md
git add . && git commit -m "测试 GitLab CI 审查"
git push origin feature/gitlab-review
# 在 GitLab 上创建 Merge Request