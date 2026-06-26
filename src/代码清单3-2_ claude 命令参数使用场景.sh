# 场景 1：进入交互式 REPL（日常开发）
claude

# 场景 2：一次性管道模式（只读任务）
claude -p "分析这段文本"

# 场景 3：继续上一次会话（意外退出后恢复）
claude -c

# 场景 4：从历史会话中选择（想恢复更早的会话）
claude -r

# 场景 5：指定启动模型（快速测试不同模型差异）
claude --model opus

# 场景 6：额外授权访问其他目录（项目外有共享库）
claude --add-dir ../lib

# 场景 7：诊断环境问题（安装失败、无法连接）
claude doctor