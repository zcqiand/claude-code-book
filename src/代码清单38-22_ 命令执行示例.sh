docker compose up -d

# 1. 部门月度报表（财务权限）
curl -X GET "http://localhost:8080/api/v1/reports/summary?department=工程部&year=2025&month=1" \
  -H "Authorization: Bearer <finance-token>" \
  -o engineering-2025-01.csv
cat engineering-2025-01.csv

# 2. 权限验证：用员工 token 调经理审批接口
curl -X POST http://localhost:8080/api/v1/reports/1/approve-as-manager \
  -H "Authorization: Bearer <employee-token>"
# 预期: 403 Forbidden -- 员工没有 APPROVE_AS_MANAGER 权限

# 3. 审计时间线
curl -X GET http://localhost:8080/api/v1/reports/1/timeline \
  -H "Authorization: Bearer <manager-token>"
# 预期: JSON 数组列出 submit / approve / approve / pay 等操作