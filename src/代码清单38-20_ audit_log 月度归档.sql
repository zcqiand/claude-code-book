-- 1. 创建归档表（按月分区）
CREATE TABLE audit_log_2025_01 (LIKE audit_log INCLUDING ALL);
ALTER TABLE audit_log_2025_01 ADD CONSTRAINT pk_audit_log_2025_01 PRIMARY KEY (id);

-- 2. 月底归档: 把 1 月数据搬到归档表
INSERT INTO audit_log_2025_01
SELECT * FROM audit_log
WHERE acted_at >= '2025-01-01' AND acted_at < '2025-02-01';

-- 3. 不删除原表数据 (只追加, 不可改)
-- 4. 查询时用 UNION ALL 跨月查询
SELECT * FROM audit_log WHERE acted_at >= ?
UNION ALL
SELECT * FROM audit_log_2025_01 WHERE acted_at >= ?
UNION ALL
SELECT * FROM audit_log_2024_12 WHERE acted_at >= ?;