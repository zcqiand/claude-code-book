# Claude Code from Basics to Project Practice - Code Listings

## 📖 Buy the Book · 购买本书

This repository is the companion code for the book. All editions & purchase links: **[https://author.xiangru.uk/books/claude-code](https://author.xiangru.uk/books/claude-code)**

- Kindle (English): https://www.amazon.com/dp/B0HR5ZVRB3
- Kindle (日本語): https://www.amazon.co.jp/dp/B0HR5RXSN5
- Kindle（繁體中文）: https://www.amazon.com/dp/B0H3M3B8GG
- Paperback (English): https://www.amazon.com/dp/B0HQC28Q2P
- Paperback (日本語): https://www.amazon.co.jp/dp/B0HQ785GSN

English | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Deutsch](README.de.md) | [Español](README.es.md)

## About This Book

Claude Code from Basics to Project Practice is a hands-on guide to agentic coding that teaches readers to deliver real projects in collaboration with Claude Code: instead of listing commands, it centers on the human-AI collaboration process and on the business code produced, walking you from your first session all the way to automated release so you master the complete workflow of "building a project together with AI." Its 40 chapters are organized into four volumes: Volume 1 lays a solid foundation in core mechanisms and basic commands (installation, CLI, context window, memory, permissions, sandboxing, slash commands, skills, tools, and subagents); Volume 2 covers integration, extension, and enterprise practice (Hooks, MCP, plugins, debugging, Agent SDK, observability, CI/CD); Volumes 3 and 4 close with two real projects built from scratch — one a full collaborative lifecycle from requirements specification, domain modeling, task breakdown, and test-driven development through build, delivery, and retrospective; the other a highly constrained enterprise project that runs from a security baseline through specification enforcement and parallel development to CI-gated release.

Tech stack and versions: The book centers on Anthropic's flagship agentic coding tool Claude Code, covering multiple entry points including terminal, IDE, SDK, API, and Web, and explaining core subsystems such as context governance, CLAUDE.md and Auto Memory, the permission system, event-driven Hooks, the MCP protocol, the Agent SDK, and CI/CD integration. The two hands-on projects are built on Next.js 15.x (App Router), React 19.x, and TypeScript 5.7 strict, with a data layer using Drizzle ORM plus the postgres driver to connect to PostgreSQL, running on Node 24.

Who this book is for: individual developers with basic programming experience who want to systematically master agentic coding; technical managers evaluating how to put AI-assisted development into practice; and students and educators who need a structured textbook. What you gain is not a command reference but the engineering ability to deliver complete projects in collaboration with Claude Code.

## What Makes This Book Different

**First, collaborative practice rather than a quick reference.** Every mechanism lands on "how to use it with Claude Code in a project" — project configuration at kickoff, sessions and checkpoints when archiving, permission rules with role isolation, Hook enforcement for audit trails — helping you build a workflow for working with AI instead of memorizing commands.

**Second, two real projects built from scratch run through the book.** One goes through the full lifecycle from requirements specification to build and delivery, and the other builds a highly constrained enterprise project from a security baseline all the way to CI-gated release; both repositories are frozen, cloneable, runnable projects, showing you how Claude Code collaborates with people in two kinds of scenarios.

**Third, the complete chain of human-AI collaborative development is covered.** From the first session, context and memory governance, and permission and sandbox boundaries, to Hooks, MCP, the Agent SDK, and CI/CD integration, and finally to going live, the book forms a progressive learning arc (concepts, operations, integration, practice) with a clear capability endpoint at each stage.

**Fourth, every mechanism comes with runnable examples.** Core mechanisms such as permissions, sandboxing, Hooks, context governance, and the memory system each come with a minimal runnable example, a parameter value table, and troubleshooting for common errors — follow along and you can run them in real development.

## Case Repositories

| Repository | Description |
| :--- | :--- |
| [lab-management-system-nextjs](https://github.com/zcqiand/lab-management-system-nextjs) @ v0.3.86-20260926 | A lab management system built on Next.js 15.x (App Router), React 19.x, and TypeScript 5.7 strict; the data layer uses Drizzle ORM plus the postgres driver to connect to PostgreSQL, running on Node 24 |
| [saas-identity-platform-nextjs](https://github.com/zcqiand/saas-identity-platform-nextjs) @ v0.7.69-20260926 | A SaaS multi-tenant multi-app identity platform built on Next.js 15.x (App Router), React 19.x, and TypeScript 5.7 strict; the data layer uses Drizzle ORM plus the postgres driver to connect to PostgreSQL, running on Node 24 |

> The companion case repositories are standalone runnable projects with frozen tags, complete tests and CI; clone and run.

## About the Code Listings

All code listings in the book are collected in this directory, corresponding to the "代码清单 N-M" (Listing N-M) caption blocks in the manuscript.

### Environment

```bash
# The book's code listings are mainly bash commands (Windows-only listings are PowerShell scripts); install Claude Code before running
npm install -g @anthropic-ai/claude-code
# Run a single listing file (using Chapter 2's "Non-Interactive Mode Example" as an example)
bash "src/代码清单2-2_ 非交互模式示例.sh"
```

### Directory Structure

```
src/
├── 代码清单1-* … 代码清单40-*   # Chapters 1-40, 149 listing files in total (named 「代码清单N-M_ 描述.扩展名」, i.e. ListingN-M_ description.ext)
└── extracted_code_manifest.json   # Index of all listings (title/lang/chapter_file/line/extracted_file/source)
```
