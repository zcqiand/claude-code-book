# Claude Code 从入门到项目实践 - 代码清单

[English](README.md) | [日本語](README.ja.md) | 简体中文 | [繁體中文](README.zh-TW.md) | [Deutsch](README.de.md) | [Español](README.es.md)

## 关于本书

《Claude Code从入门到项目实践》是一本教读者与 Claude Code 协同交付真实项目的代理式编码（Agentic Coding）实战指南：它不罗列命令，而是以人机协同过程为主角、业务代码为产出物，带你从第一次会话一路走到自动化发布，掌握「和 AI 一起把项目做出来」的完整工作流。全书 40 章分四卷：卷一打牢核心机制与基础命令（安装、CLI、上下文窗口、记忆、权限、沙箱、斜杠命令、技能、工具与子代理），卷二进入集成扩展与企业实践（Hooks、MCP、插件、调试、Agent SDK、可观测性、CI/CD），卷三与卷四用两个从零创建的真实项目收束——一个从需求规约、领域建模、任务拆解、测试驱动走到构建交付复盘的协同全流程，一个从安全基线、规范执法、并行开发走到 CI 门禁发布的高约束企业项目。

技术栈与版本：全书围绕 Anthropic 旗舰代理式编码工具 Claude Code 展开，覆盖终端、IDE、SDK、API、Web 等多入口，讲解上下文治理、CLAUDE.md 与 Auto Memory、权限系统、Hooks 事件驱动、MCP 协议、Agent SDK 与 CI/CD 集成等核心子系统；两个实战项目基于 Next.js 15.x (App Router)、React 19.x、TypeScript 5.7 strict 构建，数据层采用 Drizzle ORM 加 postgres 驱动连接 PostgreSQL，运行时为 Node 24。

目标读者：有基础编程经验、想系统掌握代理式编码的个人开发者；正在评估 AI 辅助研发落地路径的技术管理者；以及需要体系化教材的学生与教育者。读完你获得的不是一份命令清单，而是与 Claude Code 协同交付完整项目的工程能力。

## 本书特点

**第一，协同实战而非速查手册。** 每个机制都落到「在项目里怎么和 Claude Code 协同使用」——立项时的项目配置、存档时的会话与检查点、角色隔离的权限规则、审计追踪的 Hook 执法——帮你建立与 AI 协同工作的工作流，而不是背命令。

**第二，两个从零创建的真实项目贯穿。** 一个走完需求规约到构建交付的完整生命周期，一个高约束企业项目从安全基线一路建到 CI 门禁发布，两仓均为可 clone 可运行的冻结工程，让你看到 Claude Code 在两类场景中如何与人协同工作。

**第三，覆盖人机协作开发的完整链路。** 从第一次会话、上下文与记忆治理、权限与沙箱边界，到 Hooks、MCP、Agent SDK、CI/CD 集成，再到项目上线，形成渐进式学习弧线（概念、操作、集成、实战），每个阶段有明确的能力终点。

**第四，每个机制都配可运行示例。** 权限、沙箱、Hook、上下文治理、记忆系统等核心机制均给出最小可运行示例、参数取值表与常见错误排查，照着做就能在真实开发中跑通。

## 案例仓库

| 仓库名 | 说明 |
| :--- | :--- |
| [lab-management-system-nextjs](https://github.com/zcqiand/lab-management-system-nextjs) @ v0.3.86-20260926 | 基于 Next.js 15.x (App Router) 与 React 19.x、TypeScript 5.7 strict 的实验室管理系统，数据层采用 Drizzle ORM 加 postgres 驱动连接 PostgreSQL，Node 24 运行时 |
| [saas-identity-platform-nextjs](https://github.com/zcqiand/saas-identity-platform-nextjs) @ v0.7.69-20260926 | 基于 Next.js 15.x (App Router) 与 React 19.x、TypeScript 5.7 strict 的SaaS 多租户多应用身份平台，数据层采用 Drizzle ORM 加 postgres 驱动连接 PostgreSQL，Node 24 运行时 |

> 配套案例仓库为独立可跑工程，已冻结 tag，含完整测试与 CI，clone 即跑。

## 代码清单说明

本书所有代码清单均收录于本目录，对应书稿中「代码清单 N-M」标题块。

### 运行环境

```bash
# 本书代码清单以 bash 命令行为主（Windows 专属清单为 PowerShell 脚本），运行前需先安装 Claude Code
npm install -g @anthropic-ai/claude-code
# 运行单个清单文件（以第 2 章「非交互模式示例」为例）
bash "src/代码清单2-2_ 非交互模式示例.sh"
```

### 目录结构

```
src/
├── 代码清单1-* … 代码清单40-*   # 第 1-40 章，共 252 个清单文件（命名「代码清单N-M_ 描述.扩展名」）
└── extracted_code_manifest.json   # 全部清单索引（title/lang/chapter_file/line/extracted_file/source）
```
