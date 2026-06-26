
# 步骤 1：启用沙箱
claude
# 在 REPL 中输入
/sandbox
# 选择 auto-allow 模式

# 步骤 2：测试文件系统边界
# 让 Claude 创建文件到项目外
# "帮我创建 /tmp/test-sandbox.txt，内容是 hello"
# 观察是否被沙箱阻止（如果 /tmp 不在 allowWrite 里）

# 步骤 3：在项目目录内操作（默认可写）
# "帮我创建 test.txt，内容是 hello"
# 这次应该成功——项目目录在默认可写范围内

# 步骤 4：配置 allowWrite 后重试
# 在 .claude/settings.json 加上：
# "sandbox": {"enabled": true, "filesystem": {"allowWrite": ["/tmp/sandbox-test"]}}
# 重启会话后再试步骤 2，观察现在能写入

# 步骤 5：测试网络边界
# "帮我用 curl 访问 https://example.com"
# 如果 example.com 不在 allowedDomains 里，观察拦截行为