
import requests
import time
import smtplib
from email.mime.text import MIMEText

HEALTH_CHECK_URL = "http://localhost:8000/api/v1/health"
ALERT_EMAIL = "admin@example.com"

def check_health():
    try:
        response = requests.get(HEALTH_CHECK_URL, timeout=10)
        if response.status_code == 200:
            return True, "OK"
        return False, f"HTTP {response.status_code}"
    except requests.RequestException as e:
        return False, str(e)

def send_alert(message: str):
    msg = MIMEText(f"报销系统告警: {message}")
    msg["Subject"] = "[告警] 报销系统异常"
    msg["From"] = "monitor@example.com"
    msg["To"] = ALERT_EMAIL
    with smtplib.SMTP("localhost") as smtp:
        smtp.send_message(msg)

if __name__ == "__main__":
    ok, detail = check_health()
    if not ok:
        send_alert(detail)
        print(f"ALERT: {detail}")
    else:
        print(f"Health: {detail}")