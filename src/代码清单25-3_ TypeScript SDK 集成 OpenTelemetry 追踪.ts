
import { Agent, TelemetryConfig } from "@anthropic-ai/agent-sdk";
import { NodeSDK } from "@opentelemetry/sdk-node";
import { OTLPTraceExporter } from "@opentelemetry/exporter-trace-otlp-grpc";

// 1. 初始化 OpenTelemetry SDK
const otelSDK = new NodeSDK({
  traceExporter: new OTLPTraceExporter({
    url: "http://localhost:4317",
  }),
});
otelSDK.start();

// 2. 在 Agent 中启用遥测
const agent = new Agent({
  model: "claude-sonnet-4-6",
  tools: [/* 你的工具列表 */],
  systemPrompt: "你是一个代码审查助手。",
  maxTurns: 10,
  telemetry: new TelemetryConfig({ enabled: true }),
});

const result = await agent.run("审查 main.ts 的代码质量");