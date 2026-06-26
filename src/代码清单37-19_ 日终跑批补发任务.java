@Component
@RequiredArgsConstructor
@ConditionalOnProperty(name = "expense.notification.replay-cron", havingValue = "true")
public class NotificationReplayJob {

    private final AuditLogRepository auditRepo;
    private final EmailNotifier emailNotifier;

    @Scheduled(cron = "${expense.notification.replay-cron:0 0 18 * * ?}")
    public void replayFailedEmails() {
        Instant today = LocalDate.now().atStartOfDay(ZoneId.systemDefault()).toInstant();
        List<AuditLog> failures = auditRepo
            .findByActionAndActedAtGreaterThanEqual("email_send_failed", today);
        for (AuditLog failure : failures) {
            // 从 detail 字段解析原收件人 + 邮件内容, 重新发送
            emailNotifier.replay(failure.getDetail());
        }
    }
}