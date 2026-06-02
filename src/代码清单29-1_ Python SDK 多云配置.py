
from claude_code_sdk import Agent, tool
import os

# 方式一：直连 Anthropic（默认）
agent_direct = Agent(
    model="claude-sonnet-4-6",  # 2026-W17 版本锁定
    tools=[],
    system_prompt="你是一个助手。"
)

# 方式二：通过 Amazon Bedrock[16]
agent_bedrock = Agent(
    model="anthropic.claude-sonnet-4-6",
    base_url="https://bedrock-runtime.us-east-1.amazonaws.com",
    aws_region="us-east-1",
    aws_access_key_id=os.environ.get("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.environ.get("AWS_SECRET_ACCESS_KEY"),
    tools=[],
    system_prompt="你是一个助手。"
)

# 方式三：通过 Google Vertex AI[16]
agent_vertex = Agent(
    model="claude-sonnet-4-6",
    base_url="https://us-central1-aiplatform.googleapis.com",
    gcp_project="your-project-id",
    gcp_region="us-central1",
    tools=[],
    system_prompt="你是一个助手。"
)