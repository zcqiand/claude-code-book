import { Agent, Tool } from "@anthropic-ai/agent-sdk";
import * as fs from "fs";

const readFile: Tool = {
  name: "read_file",
  description: "读取文件内容。",
  inputSchema: {
    type: "object" as const,
    properties: { path: { type: "string" } },
    required: ["path"]
  },
  execute: async (input: { path: string }) => {
    try {
      return fs.readFileSync(input.path, "utf-8");
    } catch (e: any) {
      return `读取失败：${e.message}`;
    }
  }
};

const agent = new Agent({
  model: "claude-sonnet-4-6",  // 2026-W17 版本锁定
  tools: [readFile],
  systemPrompt: "你是一个代码审查助手。",
  maxTurns: 10
});

async function streamReview(): Promise<void> {
  console.log("=== 开始审查 ===\n");
  for await (const event of agent.runStream("审查 main.ts 的代码质量")) {
    if (event.type === "text") {
      process.stdout.write(event.content);
    } else if (event.type === "tool_use") {
      console.log(`\n[调用工具：${event.name}，参数：${JSON.stringify(event.input)}]`);
    } else if (event.type === "tool_result") {
      console.log(`[工具返回：${event.content.length}字]`);
    }
  }
  console.log("\n\n=== 审查完成 ===");
}

streamReview();