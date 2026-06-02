
from datetime import datetime

VALID_CATEGORIES = {"travel", "meal", "office",
                    "transport", "other"}

def validate_receipt(data: dict) -> tuple:
    """校验OCR结果，返回 (is_valid, errors)"""
    errors = []
    amount = data.get("amount")
    if amount is not None:
        try:
            amount = float(amount)
            if amount <= 0:
                errors.append("金额必须为正数")
        except (ValueError, TypeError):
            errors.append("金额格式无效")
    else:
        errors.append("缺少金额字段")

    date_str = data.get("date")
    if date_str:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            errors.append("日期格式应为 YYYY-MM-DD")

    category = data.get("category")
    if category and category not in VALID_CATEGORIES:
        errors.append(
            f"费用类型'{category}'不在合法范围内")

    return len(errors) == 0, errors