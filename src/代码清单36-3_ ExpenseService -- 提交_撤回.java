@Service
@RequiredArgsConstructor
public class ExpenseService {

    private final ExpenseReportRepository reportRepo;
    private final ApprovalOpinionService opinionService;
    private final AuditLogService auditService;

    @Transactional
    public ExpenseReport submit(Long reportId, Long submitterId) {
        ExpenseReport report = reportRepo.findById(reportId)
            .orElseThrow(() -> new ExpenseNotFoundException(reportId));

        if (!report.getSubmitterId().equals(submitterId)) {
            throw new PermissionDeniedException("只能提交自己的报销单");
        }
        if (report.getStatus() != ExpenseStatus.DRAFT) {
            throw new IllegalStateTransitionException(
                "只有 DRAFT 状态可以提交，当前: " + report.getStatus());
        }

        report.setStatus(ExpenseStatus.SUBMITTED);
        report.setUpdatedAt(Instant.now());
        reportRepo.save(report);

        auditService.log(reportId, submitterId, "submit",
            "提交报销单进入审批流");

        return report;
    }

    @Transactional
    public ExpenseReport withdraw(Long reportId, Long submitterId) {
        ExpenseReport report = reportRepo.findById(reportId)
            .orElseThrow(() -> new ExpenseNotFoundException(reportId));

        if (!report.getSubmitterId().equals(submitterId)) {
            throw new PermissionDeniedException("只能撤回自己的报销单");
        }
        if (report.getStatus() != ExpenseStatus.SUBMITTED) {
            throw new IllegalStateTransitionException(
                "只有 SUBMITTED 状态可以撤回，当前: " + report.getStatus());
        }

        report.setStatus(ExpenseStatus.DRAFT);
        report.setUpdatedAt(Instant.now());
        reportRepo.save(report);

        auditService.log(reportId, submitterId, "withdraw",
            "员工撤回，重新编辑");

        return report;
    }
}