# 单测运行
./mvnw test -Dtest='*RepositoryTest'
# 预期: 5 个测试文件 × 3 条测试 = 15 条全部通过

# 验证 Flyway V1-V5 迁移
docker compose exec postgres psql -U expense -d expense -c \
  "SELECT version, description, success FROM flyway_schema_history ORDER BY installed_rank;"
# 预期: V1__init_expense_report / V2__add_approval_record / V3__add_approval_opinion
#       V4__add_receipt / V5__add_audit_log, 5 行 success=t