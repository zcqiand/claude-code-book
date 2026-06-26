# 场景 1：命令行直接传任务
claude -p "列出当前目录下所有 TODO 注释"

# 场景 2：文件内容喂给它
cat error.log | claude -p "分析这段错误日志的根因"

# 场景 3：git diff 喂给它做审查
git diff main | claude -p "审查这些改动有没有安全风险"

# 场景 4：输出重定向到文件
claude -p "为这个项目写一份 CHANGELOG.md" > CHANGELOG.md