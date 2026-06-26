@Retryable(
    value = { MailException.class, ResourceAccessException.class },
    maxAttempts = 3,
    backoff = @Backoff(delay = 1000, multiplier = 4)            -- 1s/4s/16s 指数退避
)
public void sendEmailWithRetry(MimeMessage msg) {
    mailSender.send(msg);
}

@Recover
public void recover(MailException e, MimeMessage msg) {
    // 重试 3 次仍失败 -- 记 audit_log, 转 IM 兜底
    auditService.log(null, null, "email_send_failed",
        "邮件发送失败: " + e.getMessage() + ", 收件人: " + msg.getAllRecipients());
    imNotifier.sendDingtalk("邮件发送失败", "请人工联系审批人");
}