# ❌ 错误：硬编码密钥
api_key = "sk-ant-api03-xxxxxxxxxxxxx"  # 绝对不能这样做

# ✅ 正确：从环境变量读取
import os
api_key = os.environ.get("ANTHROPIC_API_KEY")
if not api_key:
    raise EnvironmentError("请设置 ANTHROPIC_API_KEY 环境变量")