@Transactional
public ExpenseReport approveAsManager(Long reportId, Long managerId, String comment) {
    // ... 状态变更与审计同事务 ...
    reportRepo.save(report);

    // 通知员工（事务提交后异步发，不阻塞审批）
    User submitter = userRepo.findById(report.getSubmitterId()).orElseThrow();
    emailNotifier.notifyApprovalRequest(                                    -- 通知经理: 来审批
        manager.getEmail(), report.getTitle(), reportId);

    return report;
}