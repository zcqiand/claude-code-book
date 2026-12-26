# Claude Code 從入門到專案實踐 - 程式碼清單

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | 繁體中文 | [Deutsch](README.de.md) | [Español](README.es.md)

## 關於本書

《Claude Code從入門到專案實踐》是一本教讀者與 Claude Code 協同交付真實專案的代理式編碼（Agentic Coding）實戰指南：它不羅列命令，而是以人機協同過程為主角、業務程式碼為產出物，帶你從第一次會話一路走到自動化釋出，掌握「和 AI 一起把專案做出來」的完整工作流。全書 40 章分四卷：卷一打牢核心機制與基礎命令（安裝、CLI、上下文視窗、記憶、許可權、沙箱、斜槓命令、技能、工具與子代理），卷二進入整合擴充套件與企業實踐（Hooks、MCP、外掛、除錯、Agent SDK、可觀測性、CI/CD），卷三與卷四用兩個從零建立的真實專案收束——一個從需求規約、領域建模、任務拆解、測試驅動走到構建交付覆盤的協同全流程，一個從安全基線、規範執法、並行開發走到 CI 門禁釋出的高約束企業專案。

技術棧與版本：全書圍繞 Anthropic 旗艦代理式編碼工具 Claude Code 展開，覆蓋終端、IDE、SDK、API、Web 等多入口，講解上下文治理、CLAUDE.md 與 Auto Memory、許可權系統、Hooks 事件驅動、MCP 協議、Agent SDK 與 CI/CD 整合等核心子系統；兩個實戰專案基於 Next.js 15.x (App Router)、React 19.x、TypeScript 5.7 strict 構建，資料層採用 Drizzle ORM 加 postgres 驅動連線 PostgreSQL，執行時為 Node 24。

目標讀者：有基礎程式設計經驗、想系統掌握代理式編碼的個人開發者；正在評估 AI 輔助研發落地路徑的技術管理者；以及需要體系化教材的學生與教育者。讀完你獲得的不是一份命令清單，而是與 Claude Code 協同交付完整專案的工程能力。

## 本書特點

**第一，協同實戰而非速查手冊。** 每個機制都落到「在專案裡怎麼和 Claude Code 協同使用」——立項時的專案設定、存檔時的會話與檢查點、角色隔離的許可權規則、審計追蹤的 Hook 執法——幫你建立與 AI 協同工作的工作流，而不是背命令。

**第二，兩個從零建立的真實專案貫穿。** 一個走完需求規約到構建交付的完整生命週期，一個高約束企業專案從安全基線一路建到 CI 門禁釋出，兩倉均為可 clone 可執行的凍結工程，讓你看到 Claude Code 在兩類場景中如何與人協同工作。

**第三，覆蓋人機協作開發的完整鏈路。** 從第一次會話、上下文與記憶治理、許可權與沙箱邊界，到 Hooks、MCP、Agent SDK、CI/CD 整合，再到專案上線，形成漸進式學習弧線（概念、操作、整合、實戰），每個階段有明確的能力終點。

**第四，每個機制都配可執行示例。** 許可權、沙箱、Hook、上下文治理、記憶系統等核心機制均給出最小可執行示例、引數取值表與常見錯誤排查，照著做就能在真實開發中跑通。

## 案例倉庫

| 倉庫名 | 說明 |
| :--- | :--- |
| [lab-management-system-nextjs](https://github.com/zcqiand/lab-management-system-nextjs) @ v0.3.86-20260926 | 基於 Next.js 15.x (App Router) 與 React 19.x、TypeScript 5.7 strict 的實驗室管理系統，資料層採用 Drizzle ORM 加 postgres 驅動連線 PostgreSQL，Node 24 執行時 |
| [saas-identity-platform-nextjs](https://github.com/zcqiand/saas-identity-platform-nextjs) @ v0.7.69-20260926 | 基於 Next.js 15.x (App Router) 與 React 19.x、TypeScript 5.7 strict 的SaaS 多租戶多應用身份平臺，資料層採用 Drizzle ORM 加 postgres 驅動連線 PostgreSQL，Node 24 執行時 |

> 配套案例倉庫為獨立可跑工程，已凍結 tag，含完整測試與 CI，clone 即跑。

## 程式碼清單說明

本書所有程式碼清單均收錄於本目錄，對應書稿中「程式碼清單 N-M」標題塊。

### 執行環境

```bash
# 本书代码清单以 bash 命令行为主（Windows 专属清单为 PowerShell 脚本），运行前需先安装 Claude Code
npm install -g @anthropic-ai/claude-code
# 运行单个清单文件（以第 2 章「非交互模式示例」为例）
bash "src/代码清单2-2_ 非交互模式示例.sh"
```

### 目錄結構

```
src/
├── 代码清单1-* … 代码清单40-*   # 第 1-40 章，共 252 个清单文件（命名「代码清单N-M_ 描述.扩展名」）
└── extracted_code_manifest.json   # 全部清单索引（title/lang/chapter_file/line/extracted_file/source）
```
