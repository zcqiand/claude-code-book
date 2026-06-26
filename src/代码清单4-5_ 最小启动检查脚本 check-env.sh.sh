#!/bin/bash
echo "=== Claude Code 环境检查 ==="
echo -n "claude 版本: "; claude --version 2>&1 || echo "未安装"
echo -n "网络连通: "; curl -s -o /dev/null -w "%{http_code}" https://downloads.claude.ai 2>/dev/null || echo "失败"
echo -n "PATH 含 ~/.local/bin: "; echo "$PATH" | grep -q "$HOME/.local/bin" && echo "是" || echo "否"
echo "=== 检查完毕 ==="