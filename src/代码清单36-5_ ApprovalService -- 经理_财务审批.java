@Service
@RequiredArgsConstructor
public class ApprovalService {

    private final ExpenseReportRepository reportRepo;
    private final ApprovalRecordRepository recordRepo;
    private final ApprovalOpinionService opinionService;
    private final UserRepository userRepo;                  -- 由 Spring Security UserDetailsService 替代
    private final AuditLogService auditService;

    @Transactional
    public ExpenseReport approveAsManager(Long reportId, Long managerId, String comment) {
        ExpenseReport report = reportRepo.findById(reportId)
            .orElseThrow(() -> new ExpenseNotFoundException(reportId));
        User manager = userRepo.findById(managerId)
            .orElseThrow(() -> new UserNotFoundException(managerId));
        User submitter = userRepo.findById(report.getSubmitterId())
            .orElseThrow(() -> new UserNotFoundException(report.getSubmitterId()));

        if (report.getStatus() != ExpenseStatus.SUBMITTED) {
            throw new IllegalStateTransitionException("不在 SUBMITTED 状态");
        }
        if (!submitter.getManagerId().equals(managerId)) {
            throw new PermissionDeniedException("只能审批直属下属的单子");
        }

        // 写入审批记录
        ApprovalRecord record = ApprovalRecord.builder()
            .reportId(reportId)
            .approverId(managerId)
            .level(ApprovalLevel.MANAGER)
            .action("approve")
            .comment(comment)
            .actedAt(Instant.now())
            .build();
        recordRepo.save(record);

        // 调用 LLM 生成审批意见
        String opinionText = opinionService.generateAndSave(report, record, ApprovalLevel.MANAGER);
        // opinionService 内部完成: prompt 构造 -> claude-opus-4-7 -> JSON 解析 -> 验证 -> 持久化

        // 状态推进
        report.setStatus(ExpenseStatus.SUBMITTED);          -- 等待财务总监（如需两级）或直接 APPROVED
        if (report.getAmount().compareTo(new BigDecimal("1000")) < 0) {
            report.setStatus(ExpenseStatus.APPROVED);     -- 金额 < 1000，经理单级审批后直接 APPROVED
        }
        report.setUpdatedAt(Instant.now());
        reportRepo.save(report);

        auditService.log(reportId, managerId, "approve",
            "经理审批通过，意见: " + opinionText);

        return report;
    }
}