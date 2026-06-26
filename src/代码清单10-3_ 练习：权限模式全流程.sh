
# 步骤 1：从 default 模式启动
claude
# 让 Claude 编辑一个文件，观察权限提示
# 按 Shift+Tab 切换到 acceptEdits

# 步骤 2：acceptEdits 模式快速迭代
# 让 Claude 修改多个文件，观察无提示直接执行
# 完成后用 git diff 检查所有修改

# 步骤 3：plan 模式探索代码库
Shift+Tab    # 切换到 plan
# 让 Claude 分析代码结构，观察只输出计划不执行

# 步骤 4：在 settings.json 配置默认模式
cat > .claude/settings.json <<'EOF'
{
  "permissions": {
    "defaultMode": "acceptEdits",
    "allow": ["Bash(git *)", "Bash(npm test *)"],
    "deny": ["Bash(rm -rf *)"]
  }
}
EOF

# 步骤 5：如果账户支持，体验 auto 模式
Shift+Tab    # 切换到 auto（需要 Max/Team/Enterprise 账户）
# 执行一个多步任务，观察分类器的放行和阻止

# 步骤 6：查看当前权限状态
/permissions