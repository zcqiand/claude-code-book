docker compose exec postgres psql -U expense -d expense <<'SQL'
-- 5 张表都存在
\dt

-- 验证报销单 + 审批记录 + LLM 意见的关联查询
SELECT
    er.id            AS report_id,
    er.title,
    er.amount,
    er.status,
    ar.level         AS approval_level,
    ar.action        AS approval_action,
    ao.model         AS llm_model,
    ao.opinion_text
FROM expense_report er
JOIN approval_record  ar ON ar.report_id = er.id
JOIN approval_opinion ao ON ao.approval_record_id = ar.id
WHERE er.id = 1;

-- 预期输出：1 行，approval_level=MANAGER, llm_model=claude-opus-4-7