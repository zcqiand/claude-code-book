docker compose up -d
# 等待 backend 启动完成

# 1. 员工提交报销单（金额 3500，触发两级审批）
curl -X POST http://localhost:8080/api/v1/reports/1/submit \
  -H "Authorization: Bearer <employee-token>"

# 2. 经理审批
curl -X POST http://localhost:8080/api/v1/reports/1/approve \
  -H "Authorization: Bearer <manager-token>" \
  -d '{"comment": "同意"}'

# 3. 财务总监审批（金额 >= 1000 触发）
curl -X POST http://localhost:8080/api/v1/reports/1/approve-as-director \
  -H "Authorization: Bearer <finance-token>" \
  -d '{"comment": "已核对票据"}'

# 4. 财务打款
curl -X POST http://localhost:8080/api/v1/reports/1/mark-paid \
  -H "Authorization: Bearer <finance-token>"

# 5. 验证 5 张表的状态
docker compose exec postgres psql -U expense -d expense -c \
  "SELECT id, status FROM expense_report WHERE id = 1;        -- PAID
   SELECT action, model FROM approval_opinion
   JOIN approval_record ON approval_opinion.approval_record_id = approval_record.id
   WHERE approval_record.report_id = 1;                      -- claude-opus-4-7
   SELECT action FROM audit_log WHERE report_id = 1
   ORDER BY acted_at;                                        -- submit/approve/approve/pay"