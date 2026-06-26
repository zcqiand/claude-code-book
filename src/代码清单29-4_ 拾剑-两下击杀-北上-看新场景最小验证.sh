#!/usr/bin/env bash
# NPC + 物品 + 背包 + 移动最小验证（PowerShell Git Bash / Linux bash 通用）
set -uo pipefail
cd code/text-adventure-rpg || { echo "[FAIL] 未找到仓库"; exit 1; }
pip install -e . -q || { echo "[FAIL] 安装失败"; exit 1; }

# 命令序列：拿剑后两下击杀哥布林，north 进密林，look 重打场景
#   take sword → attack goblin → attack goblin → north → look → quit
#   拿剑后攻击力 max(徒手2, sword8)=8；两下击杀 hp=15 哥布林（仅第1下承反击4，30→26）
#   north 时哥布林已死、alive_npcs 空 → _act_go 放行进 deep_forest
OUTPUT=$(printf '%s\n' "take sword" "attack goblin" "attack goblin" \
    "north" "look" "quit" | text-rpg 2>&1)

ALL_OK=1
for needle in "你拾起了 锈迹斑斑的短剑" "造成 8 点伤害" "造成 7 点伤害" \
              "哥布林呜咽一声倒在落叶堆里" "幽暗密林深处"; do
    if printf '%s' "$OUTPUT" | grep -q "$needle"; then
        echo "[OK] 命中：$needle"
    else
        echo "[FAIL] 未命中：$needle"; ALL_OK=0
    fi
done
[ "$ALL_OK" -eq 1 ] && echo "[OK] 拾剑-击杀-北上验证通过" || echo "[FAIL] 验证失败"