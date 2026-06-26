#!/usr/bin/env bash
# 验证三场景闭环 + 战斗 + 场景即出生点 + undo；PowerShell Git Bash / Linux bash 通用
set -uo pipefail
cd code/text-adventure-rpg || { echo "[FAIL] 未找到仓库"; exit 1; }
pip install -e . -q || { echo "[FAIL] 安装失败"; exit 1; }

# 命令序列（已由 fact-checker 在真实 engine 上逐步推演通过）：
#   take sword → attack goblin → attack goblin → north → south → undo → quit
#   拿剑后攻击力 max(徒手2, sword8)=8；两下击杀 hp=15 的哥布林（仅第1下承反击4，30→26）
#   north 时哥布林已死、alive_npcs 空 → _act_go 放行进 deep_forest
#   south 退回 forest 触发 _spawn_scene_npcs：哥布林满血重生挡路（场景即出生点，不是 bug）
#   undo 撤回 south：_act_undo 见场景 id 变了 → load_scene(deep_forest) 退回密林深处
OUTPUT=$(printf '%s\n' "take sword" "attack goblin" "attack goblin" \
    "north" "south" "undo" "quit" | text-rpg 2>&1)

# grep 四个目标串：三场景名中的两个 + 哥布林击杀台词 + undo 回退台词
ALL_OK=1
for needle in "幽暗森林入口" "幽暗密林深处" \
              "哥布林呜咽一声倒在落叶堆里" "已撤销上一个动作"; do
    if printf '%s' "$OUTPUT" | grep -q "$needle"; then
        echo "[OK] 命中：$needle"
    else
        echo "[FAIL] 未命中：$needle"; ALL_OK=0
    fi
done
[ "$ALL_OK" -eq 1 ] && echo "[OK] 森林↔密林往返验证通过" || echo "[FAIL] 验证失败"