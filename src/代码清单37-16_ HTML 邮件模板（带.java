public void notifyApprovalRequestHtml(String managerEmail, String reportTitle,
                                       Long reportId, String submitterName, String amount) {
    MimeMessage msg = mailSender.createMimeMessage();
    MimeMessageHelper helper = new MimeMessageHelper(msg, true, "UTF-8");
    helper.setFrom(username);
    helper.setTo(managerEmail);
    helper.setSubject("待审批：报销单 #" + reportId + " - " + reportTitle);

    String html = """
        <html>
        <body style="font-family: -apple-system, sans-serif; max-width: 600px; margin: auto;">
          <h2 style="color: #1890ff;">报销单待审批</h2>
          <table style="width: 100%%; border-collapse: collapse;">
            <tr><td style="padding: 8px; background: #f5f5f5;">报销单号</td>
                <td style="padding: 8px;">#%d</td></tr>
            <tr><td style="padding: 8px; background: #f5f5f5;">标题</td>
                <td style="padding: 8px;">%s</td></tr>
            <tr><td style="padding: 8px; background: #f5f5f5;">金额</td>
                <td style="padding: 8px;">¥%s</td></tr>
            <tr><td style="padding: 8px; background: #f5f5f5;">申请人</td>
                <td style="padding: 8px;">%s</td></tr>
          </table>
          <p>
            <a href="https://expense.example.com/reports/%d" style="background: #1890ff; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; display: inline-block; margin-right: 12px;">查看详情</a>
            <a href="https://expense.example.com/reports/%d/approve" style="background: #52c41a; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; display: inline-block;">同意</a>
            <a href="https://expense.example.com/reports/%d/reject" style="background: #ff4d4f; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; display: inline-block; margin-left: 12px;">驳回</a>
          </p>
          <p style="color: #999; font-size: 12px;">本邮件由系统自动发送，请勿直接回复。</p>
        </body>
        </html>
        """.formatted(reportId, reportTitle, amount, submitterName, reportId, reportId, reportId);

    helper.setText(html, true);                               -- 第二个参数 true 表示 HTML
    mailSender.send(msg);
}