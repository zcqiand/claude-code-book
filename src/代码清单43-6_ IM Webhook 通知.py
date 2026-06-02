
import urllib.request
import json as json_lib

class IMNotifier:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def send_dingtalk(self, title: str,
                      text: str) -> bool:
        """发送钉钉机器人消息"""
        payload = {
            "msgtype": "markdown",
            "markdown": {
                "title": title,
                "text": text
            }
        }
        return self._post(payload)

    def send_slack(self, channel: str,
                   text: str) -> bool:
        """发送Slack消息"""
        payload = {
            "channel": channel,
            "text": text
        }
        return self._post(payload)

    def _post(self, payload: dict) -> bool:
        data = json_lib.dumps(
            payload, ensure_ascii=False
        ).encode("utf-8")
        req = urllib.request.Request(
            self.webhook_url,
            data=data,
            headers={"Content-Type":
                     "application/json"}
        )
        try:
            with urllib.request.urlopen(
                    req, timeout=10) as resp:
                return resp.status == 200
        except Exception as e:
            print(f"IM通知发送失败: {e}")
            return False