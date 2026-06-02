
import json

APPROVAL_RULES = [
    {
        "name": "标准报销",
        "condition": {"amount_max": 5000},
        "steps": ["manager", "finance"]
    },
    {
        "name": "大额报销",
        "condition": {"amount_min": 5000},
        "steps": ["manager", "director", "finance"]
    },
    {
        "name": "小额报销",
        "condition": {"amount_max": 500},
        "steps": ["manager"]
    }
]

def get_approval_steps(amount: float) -> list:
    for rule in APPROVAL_RULES:
        cond = rule["condition"]
        if "amount_max" in cond and amount > cond["amount_max"]:
            continue
        if "amount_min" in cond and amount < cond["amount_min"]:
            continue
        return rule["steps"]
    return ["manager", "finance"]  # 默认走标准流程