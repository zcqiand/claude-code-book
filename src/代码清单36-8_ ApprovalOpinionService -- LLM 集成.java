@Service
@RequiredArgsConstructor
public class ApprovalOpinionService {

    private final OpinionModelClient modelClient;          -- AnthropicOpinionClient 实现
    private final ApprovalOpinionRepository opinionRepo;

    @Transactional
    public String generateAndSave(ExpenseReport report, ApprovalRecord record, ApprovalLevel level) {
        String prompt = buildPrompt(report, record, level);
        String raw = modelClient.generate(prompt);          -- 调用 claude-opus-4-7
        OpinionPayload payload = parseAndValidate(raw);    -- 验证-修复循环
        ApprovalOpinion opinion = ApprovalOpinion.builder()
            .reportId(report.getId())
            .approvalRecordId(record.getId())
            .opinionText(payload.summary)
            .model("claude-opus-4-7")
            .promptTokens(payload.promptTokens)
            .completionTokens(payload.completionTokens)
            .generatedAt(Instant.now())
            .build();
        opinionRepo.save(opinion);
        return payload.summary;
    }

    private String buildPrompt(ExpenseReport r, ApprovalRecord a, ApprovalLevel level) {
        return String.format("""
            你是企业财务审批助理。请基于以下信息生成结构化审批意见：
            - 报销单标题: %s
            - 金额: %s 元
            - 费用类型: %s
            - 申请人描述: %s
            - 审批级别: %s
            - 审批动作: %s
            - 审批人备注: %s

            请用 JSON 格式返回：
            {"summary": "审批意见（50-200 字）", "risk_level": "low|medium|high", "suggestion": "建议"}
            """, r.getTitle(), r.getAmount(), r.getCategory(), r.getDescription(),
               level, a.getAction(), a.getComment());
    }
}