
# 如果你更熟悉 TypeScript
mkdir my-first-agent-ts && cd my-first-agent-ts
npm init -y
npm install @anthropic-ai/agent-sdk @anthropic-ai/sdk

# 验证安装
node -e "const { Agent } = require('@anthropic-ai/agent-sdk'); console.log('SDK 安装成功')"