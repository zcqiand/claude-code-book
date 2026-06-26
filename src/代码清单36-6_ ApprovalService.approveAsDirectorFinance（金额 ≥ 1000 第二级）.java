@Transactional
public ExpenseReport approveAsDirectorFinance(Long reportId, Long financeId, String comment) {
    ExpenseReport report = reportRepo.findById(reportId)
        .orElseThrow(() -> new ExpenseNotFoundException(reportId));
    User finance = userRepo.findById(financeId)
        .orElseThrow(() -> new UserNotFoundException(financeId));

    if (report.getStatus() != ExpenseStatus.SUBMITTED) {
        throw new IllegalStateTransitionException("不在 SUBMITTED 状态");
    }
    if (finance.getRole() != UserRole.FINANCE) {
        throw new PermissionDeniedException("只有财务角色可以执行此操作");
    }
    if (report.getAmount().compareTo(new BigDecimal("1000")) < 0) {
        throw new IllegalStateTransitionException(
            "金额 < 1000 不需要财务总监审批");
    }
    // 验证经理已批（两级审批必须先 MANAGER 再 DIRECTOR_FINANCE）
    Optional<ApprovalRecord> managerRecord = recordRepo
        .findTopByReportIdOrderByActedAtDesc(reportId);
    if (managerRecord.isEmpty()
        || managerRecord.get().getLevel() != ApprovalLevel.MANAGER
        || !"approve".equals(managerRecord.get().getAction())) {
        throw new IllegalStateTransitionException("经理未先批准");
    }

    ApprovalRecord record = ApprovalRecord.builder()
        .reportId(reportId)
        .approverId(financeId)
        .level(ApprovalLevel.DIRECTOR_FINANCE)
        .action("approve")
        .comment(comment)
        .actedAt(Instant.now())
        .build();
    recordRepo.save(record);

    String opinionText = opinionService.generateAndSave(report, record, ApprovalLevel.DIRECTOR_FINANCE);

    report.setStatus(ExpenseStatus.APPROVED);
    report.setUpdatedAt(Instant.now());
    reportRepo.save(report);

    auditService.log(reportId, financeId, "approve_director_finance",
        "财务总监审批通过，意见: " + opinionText);

    return report;
}