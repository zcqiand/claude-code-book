
import base64
import json
from pathlib import Path
from anthropic import Anthropic

class OCRService:
    def __init__(self, api_key: str = None):
        self.client = Anthropic(api_key=api_key)

    def extract_receipt_info(self, image_path: str) -> dict:
        """从票据图片中提取报销所需信息"""
        img_bytes = Path(image_path).read_bytes()
        img_b64 = base64.standard_b64encode(img_bytes).decode()

        ext = Path(image_path).suffix.lower()
        media_type = {
            ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".png": "image/png", ".gif": "image/gif",
            ".webp": "image/webp",
        }.get(ext, "image/jpeg")

        response = self.client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "image",
                     "source": {"type": "base64",
                                "media_type": media_type,
                                "data": img_b64}},
                    {"type": "text", "text": self._build_prompt()}
                ]
            }]
        )
        text = response.content[0].text
        return self._parse_response(text)

    def _build_prompt(self) -> str:
        return (
            "请识别这张票据并提取以下信息，"
            "以JSON格式返回：\n"
            "vendor: 商家名称\n"
            "amount: 总金额（数字）\n"
            "category: 费用类别"
            "（travel/meal/office/transport/other）\n"
            "date: 消费日期（YYYY-MM-DD）\n"
            "invoice_number: 发票号码\n"
            "如果某字段无法识别，填null。"
        )

    def _parse_response(self, text: str) -> dict:
        text = text.strip()
        # 剥离可能的代码块标记
        FENCE = chr(96) * 3  # 三个反引号
        if text.startswith(FENCE):
            text = text.split("\n", 1)[1]
            text = text.rsplit(FENCE, 1)[0]
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return {"raw_text": text, "parse_error": True}