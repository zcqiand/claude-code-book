
from claude_code_sdk import Agent, tool, TelemetryConfig
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import (
    OTLPSpanExporter,
)

# 1. 配置 OpenTelemetry 导出器（发送到 Jaeger/Zipkin/Grafana 等）
provider = TracerProvider()
provider.add_span_processor(
    BatchSpanProcessor(
        OTLPSpanExporter(endpoint="http://localhost:4317")
    )
)
trace.set_tracer_provider(provider)

# 2. 在 Agent 中启用遥测
@tool
def read_file(path: str) -> str:
    """读取文件内容。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"读取失败：{e}"

agent = Agent(
    model="claude-sonnet-4-6",
    tools=[read_file],
    system_prompt="你是一个代码审查助手。",
    max_turns=10,
    telemetry=TelemetryConfig(
        enabled=True,
        # SDK 会自动创建 trace，每个代理循环迭代是一个 span
        # 每个 span 包含：模型调用耗时、token 用量、工具调用记录
    ),
)

result = agent.run("审查 main.py 的代码质量")