# 把日志喂给它，让它找异常
tail -200 app.log | claude -p "找出所有异常并分类"

# 对比当前分支与 main 的差异
git diff main --name-only | claude -p "审查这些文件有没有安全问题"