@Transactional
public ExpenseReport approveAsManager(Long reportId, Long managerId, String comment) {
    // 1. 业务事件: approval_record (业务人员能看懂)
    ApprovalRecord record = ApprovalRecord.builder()
        .reportId(reportId).approverId(managerId)
        .level(ApprovalLevel.MANAGER).action("approve").comment(comment)
        .actedAt(Instant.now()).build();
    recordRepo.save(record);

    // 2. 技术审计: audit_log (技术细节, 包含 IP / 请求 ID / payload 摘要)
    auditService.log(reportId, managerId, "approve",
        "{\"comment\": \"" + comment + "\", " +
        "\"ip\": \"" + RequestContextHolder.getRequestAttributes() + "\", " +
        "\"request_id\": \"" + MDC.get("requestId") + "\"}");

    return report;
}