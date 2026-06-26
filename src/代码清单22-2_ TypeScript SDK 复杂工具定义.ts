
import { Agent, Tool } from "@anthropic-ai/agent-sdk";
import { execSync } from "child_process";

const searchCode: Tool = {
  name: "search_code",
  description: "在当前项目中搜索代码模式。使用 ripgrep 语法，返回匹配的文件名和行号。",
  inputSchema: {
    type: "object" as const,
    properties: {
      pattern: {
        type: "string",
        description: "搜索模式，支持正则表达式"
      },
      file_type: {
        type: "string",
        description: "文件类型过滤",
        enum: ["py", "ts", "js", "go", "java", "all"],
        default: "py"
      },
      max_results: {
        type: "integer",
        description: "最大返回结果数",
        default: 20
      },
      case_sensitive: {
        type: "boolean",
        description: "是否区分大小写",
        default: false
      }
    },
    required: ["pattern"]
  },
  execute: async (input: any) => {
    const allowed = ["py", "ts", "js", "go", "java", "all"];
    const fileType = input.file_type || "py";
    if (!allowed.includes(fileType)) {
      return `错误：file_type 必须是 ${allowed.join(", ")} 之一`;
    }
    try {
      let cmd = `rg --json -n`;
      if (!input.case_sensitive) cmd += " -i";
      cmd += ` --max-count ${input.max_results || 20}`;
      if (fileType !== "all") cmd += ` --type ${fileType}`;
      cmd += ` "${input.pattern}"`;
      const output = execSync(cmd, { timeout: 10000, encoding: "utf-8" });
      return output.substring(0, 3000);
    } catch (e: any) {
      if (e.status === 1) return "未找到匹配结果";
      return `搜索失败：${e.message}`;
    }
  }
};