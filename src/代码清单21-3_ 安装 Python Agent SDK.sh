
# 第一步：创建项目目录并安装 SDK
mkdir my-first-agent && cd my-first-agent
pip install claude-code-sdk anthropic

# 第二步：设置 API 密钥（如果你已经通过 CLI 认证过，可以跳过）
export ANTHROPIC_API_KEY="your-api-key"

# 第三步：验证安装
python -c "from claude_code_sdk import Agent; print('SDK 安装成功')"