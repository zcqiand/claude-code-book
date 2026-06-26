-- 查 claude-opus-4-7 生成的所有审批意见（用于成本分析 + 模型升级回溯）
SELECT ao.report_id, ao.opinion_text, ao.prompt_tokens, ao.completion_tokens
FROM approval_opinion ao
WHERE ao.model = 'claude-opus-4-7'
ORDER BY ao.generated_at DESC
LIMIT 100;