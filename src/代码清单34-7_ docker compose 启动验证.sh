cd expense-reimbursement
docker compose up -d                       # 后台启动 postgres / backend / frontend
docker compose logs -f backend             # 查看 Spring Boot 启动日志
# 等待 "Started ExpenseApplication" 字样

# 验证 Flyway 已应用 V1-V5 迁移
docker compose exec postgres psql -U expense -d expense \
  -c "SELECT version, description FROM flyway_schema_history ORDER BY installed_rank;"

# 验证 5 张表已创建
docker compose exec postgres psql -U expense -d expense \
  -c "\dt"

# 访问 OpenAPI 文档
open http://localhost:8080/swagger-ui.html