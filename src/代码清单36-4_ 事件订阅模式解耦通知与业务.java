// 1. 事件定义
public record ReportSubmittedEvent(Long reportId, Long submitterId, Long managerId) {}
public record ReportApprovedEvent(Long reportId, Long approverId, ExpenseStatus newStatus) {}

// 2. 业务侧发布事件（在 @Transactional 方法内）
@Transactional
public ExpenseReport submit(Long reportId, Long submitterId) {
    // ... 状态变更 + audit_log ...
    eventPublisher.publishEvent(new ReportSubmittedEvent(reportId, submitterId, managerId));
    return report;
}

// 3. 通知侧订阅事件（事务提交后才执行）
@Component
@RequiredArgsConstructor
public class NotificationListener {
    private final EmailNotifier emailNotifier;
    private final IMNotifier imNotifier;

    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    public void onReportSubmitted(ReportSubmittedEvent event) {
        // 事务已提交, 此时发邮件才安全
        emailNotifier.notifyApprovalRequest(...);
    }
}