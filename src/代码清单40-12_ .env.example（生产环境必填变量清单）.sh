# ===== 数据库（必填）=====
DB_HOST=db.prod.example.com
DB_PORT=5432
DB_NAME=expense
DB_USER=expense
DB_PASSWORD=                          # 从密钥管理服务注入, 不入代码

# ===== LLM（必填, claude-opus-4-7）=====
ANTHROPIC_API_KEY=                    # Claude API key, 从密钥管理服务注入

# ===== 钉钉通知（必填）=====
DINGTALK_WEBHOOK_URL=                 # https://oapi.dingtalk.com/robot/send?access_token=xxx

# ===== Spring 配置（可选, 有默认值）=====
SPRING_PROFILES_ACTIVE=prod
SERVER_PORT=8080
JVM_OPTS=-Xms512m -Xmx2g              # JVM 调优

# ===== 备份（可选）=====
BACKUP_S3_BUCKET=expense-backups      # 备份桶名
BACKUP_RETENTION_DAYS=30