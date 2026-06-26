CREATE MATERIALIZED VIEW monthly_department_summary AS
SELECT
    EXTRACT(YEAR FROM er.created_at) AS year,
    EXTRACT(MONTH FROM er.created_at) AS month,
    u.department,
    er.category,
    COALESCE(SUM(er.amount), 0) AS total_amount,
    COUNT(er.id) AS report_count
FROM expense_report er
JOIN users u ON er.submitter_id = u.id
WHERE er.status = 'PAID'
GROUP BY year, month, u.department, er.category;

CREATE UNIQUE INDEX idx_monthly_summary_pk
    ON monthly_department_summary(year, month, department, category);