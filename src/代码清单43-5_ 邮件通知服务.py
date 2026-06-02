
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class EmailNotifier:
    def __init__(self, smtp_host: str,
                 smtp_port: int,
                 username: str,
                 password: str,
                 sender: str):
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.sender = sender

    def send_notification(self, to: str,
                          subject: str,
                          body: str) -> bool:
        msg = MIMEMultipart("alternative")
        msg["From"] = self.sender
        msg["To"] = to
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "html", "utf-8"))

        try:
            with smtplib.SMTP(self.smtp_host,
                              self.smtp_port) as s:
                s.starttls()
                s.login(self.username, self.password)
                s.sendmail(self.sender, to,
                           msg.as_string())
            return True
        except smtplib.SMTPException as e:
            print(f"邮件发送失败: {e}")
            return False

    def notify_approval_request(
            self, manager_email: str,
            report_title: str,
            report_id: int):
        subject = f"待审批：{report_title}"
        body = (f"<p>您有一张新的报销单待审批：</p>"
                f"<p><b>{report_title}</b></p>"
                f"<p>请登录系统查看详情。</p>")
        return self.send_notification(
            manager_email, subject, body)