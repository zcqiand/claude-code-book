import re

# 敏感模式定义
SENSITIVE_PATTERNS = [
    (r"\b\d{17}[\dXx]\b", "[身份证已脱敏]"),      # 身份证
    (r"\b1[3-9]\d{9}\b", "[手机号已脱敏]"),         # 手机号
    (r"\b[\w.-]+@[\w.-]+\.\w+\b", "[邮箱已脱敏]"),  # 邮箱
    (r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", "[IP已脱敏]"),  # IP地址
    (r"\b[\w-]+\.internal\.yourcompany\.com\b", "[内部域名已脱敏]"),
]

def filter_output(text: str) -> str:
    """扫描并替换输出中的敏感信息"""
    for pattern, replacement in SENSITIVE_PATTERNS:
        text = re.sub(pattern, replacement, text)
    return text

# 在代理返回结果后过滤
result = await agent.run(user_input)
safe_result = filter_output(result.text)