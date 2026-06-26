@Service
@RequiredArgsConstructor
public class EmailNotifier {

    @Value("${spring.mail.host}") private String smtpHost;
    @Value("${spring.mail.port}") private int smtpPort;
    @Value("${spring.mail.username}") private String username;
    @Value("${spring.mail.password}") private String password;

    private final JavaMailSender mailSender;

    public void notifyApprovalRequest(String managerEmail, String reportTitle, Long reportId) {
        SimpleMailMessage msg = new SimpleMailMessage();
        msg.setFrom(username);
        msg.setTo(managerEmail);
        msg.setSubject("待审批：报销单 #" + reportId + " - " + reportTitle);
        msg.setText("您有一张新的报销单待审批，请登录系统查看详情。");
        mailSender.send(msg);
    }

    public void notifyApprovalResult(String employeeEmail, String reportTitle, String result) {
        SimpleMailMessage msg = new SimpleMailMessage();
        msg.setFrom(username);
        msg.setTo(employeeEmail);
        msg.setSubject("审批结果：报销单 - " + reportTitle);
        msg.setText("您的报销单审批结果: " + result);
        mailSender.send(msg);
    }
}