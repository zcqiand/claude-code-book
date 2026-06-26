# 步骤 1：新建会话，查看启动时的上下文水位
claude
# 在 REPL 中输入
/context

# 步骤 2：让 Claude 读几个文件，观察上下文增长
# 告诉 Claude：读 src/ 下所有 TypeScript 文件并总结架构
# 然后再看一次 /context

# 步骤 3：主动压缩
/compact
# 压缩完成后立即再看 /context，对比压缩前后

# 步骤 4：把关键约定写入 auto memory
# 告诉 Claude：
# 请把以下约定写入 auto memory：
# 1. 本项目用 pnpm 不用 npm
# 2. 所有 API handler 放在 src/api/handlers/
# 3. 数据库迁移用 prisma