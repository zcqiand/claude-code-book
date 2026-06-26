@Transactional
public ExpenseReport reject(Long reportId, Long approverId, String reason) {
    if (reason == null || reason.isBlank()) {
        throw new ValidationException("拒绝必须填写理由");
    }
    ExpenseReport report = reportRepo.findById(reportId)
        .orElseThrow(() -> new ExpenseNotFoundException(reportId));
    if (report.getStatus() != ExpenseStatus.SUBMITTED) {
        throw new IllegalStateTransitionException("不在 SUBMITTED 状态");
    }
    User approver = userRepo.findById(approverId)
        .orElseThrow(() -> new UserNotFoundException(approverId));
    User submitter = userRepo.findById(report.getSubmitterId())
        .orElseThrow(() -> new UserNotFoundException(report.getSubmitterId()));

    // MANAGER 只能驳回自己的直属下属；DIRECTOR_FINANCE 可驳回任何
    if (approver.getRole() == UserRole.MANAGER
        && !submitter.getManagerId().equals(approverId)) {
        throw new PermissionDeniedException("只能驳回直属下属的单子");
    }

    ApprovalRecord record = ApprovalRecord.builder()
        .reportId(reportId)
        .approverId(approverId)
        .level(approver.getRole() == UserRole.MANAGER
               ? ApprovalLevel.MANAGER : ApprovalLevel.DIRECTOR_FINANCE)
        .action("reject")
        .comment(reason)
        .actedAt(Instant.now())
        .build();
    recordRepo.save(record);

    opinionService.generateAndSave(report, record, record.getLevel());

    report.setStatus(ExpenseStatus.REJECTED);
    report.setRejectedReason(reason);
    report.setUpdatedAt(Instant.now());
    reportRepo.save(report);

    auditService.log(reportId, approverId, "reject", "驳回: " + reason);
    return report;
}

@Transactional
public ExpenseReport markAsPaid(Long reportId, Long financeId) {
    ExpenseReport report = reportRepo.findById(reportId)
        .orElseThrow(() -> new ExpenseNotFoundException(reportId));
    if (report.getStatus() != ExpenseStatus.APPROVED) {
        throw new IllegalStateTransitionException("只有 APPROVED 状态可以打款");
    }
    User finance = userRepo.findById(financeId)
        .orElseThrow(() -> new UserNotFoundException(financeId));
    if (finance.getRole() != UserRole.FINANCE) {
        throw new PermissionDeniedException("只有财务可以打款");
    }

    report.setStatus(ExpenseStatus.PAID);
    report.setUpdatedAt(Instant.now());
    reportRepo.save(report);

    auditService.log(reportId, financeId, "pay", "财务完成打款");
    return report;
}