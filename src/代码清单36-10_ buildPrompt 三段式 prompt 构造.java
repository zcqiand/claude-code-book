private String buildPrompt(ExpenseReport r, ApprovalRecord a, ApprovalLevel level) {
    return """
        你是企业财务审批助理。请基于以下信息生成结构化审批意见。

        ## 上下文
        - 报销单标题: %s
        - 金额: %s 元
        - 费用类型: %s
        - 申请人描述: %s
        - 审批级别: %s
        - 审批动作: %s
        - 审批人备注: %s

        ## 输出格式（必须严格遵循）
        返回 JSON 对象，不要任何额外文字或 markdown 代码块围栏：
        {
          "summary": "审批意见（50-200 字）",
          "risk_level": "low|medium|high",
          "suggestion": "给审批人的具体建议"
        }

        如果无法判断，请把对应字段填 null 而不是省略。
        """.formatted(
            r.getTitle(), r.getAmount().toPlainString(), r.getCategory(),
            r.getDescription() == null ? "（无）" : r.getDescription(),
            level, a.getAction(),
            a.getComment() == null ? "（无）" : a.getComment()
        );
}