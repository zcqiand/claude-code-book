-- 已有索引（V1 迁移时建）
CREATE INDEX idx_expense_report_status ON expense_report(status);
CREATE INDEX idx_expense_report_submitter ON expense_report(submitter_id);

-- 报表高频过滤: 按部门 + 月份 + 状态查
CREATE INDEX idx_expense_report_status_created ON expense_report(status, created_at);
CREATE INDEX idx_expense_report_amount ON expense_report(amount) WHERE status = 'PAID';