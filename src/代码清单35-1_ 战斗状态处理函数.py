from dataclasses import dataclass, field
from typing import Optional

@dataclass
class CombatState:
    enemies: list  # 敌人角色列表
    turn_order: list = field(default_factory=list)
    current_turn_index: int = 0
    turn_count: int = 0
    player_fled: bool = False
    loot: list = field(default_factory=list)

def handle_combat(ctx: GameContext, user_input: str) -> GameState:
    """处理战斗状态的玩家输入"""
    combat = ctx.combat_state
    if combat is None:
        return GameState.EXPLORING

    current = combat.turn_order[combat.current_turn_index]

    # 如果当前行动者是敌人，执行 AI 逻辑
    if current != ctx.player:
        enemy_action = choose_enemy_action(current, ctx.player)
        execute_action(enemy_action, current, ctx.player)
        combat.current_turn_index = _advance_turn(combat)
        return _check_battle_end(combat, ctx)

    # 玩家回合
    parts = user_input.strip().lower().split()
    if parts[0] == "attack":
        target = combat.enemies[0]  # 简化：默认攻击第一个敌人
        damage = calc_damage(current.atk, target.defense, current.level)
        target.hp -= damage
        print(f"你造成了 {damage} 点伤害！")
    elif parts[0] == "skill" and len(parts) > 1:
        # 技能逻辑在第 34 章的 Skill 系统基础上扩展
        print(f"使用技能: {parts[1]}")
    elif parts[0] == "flee":
        if random.random() < 0.4:  # 40% 逃跑成功率
            print("逃跑成功！")
            combat.player_fled = True
            return GameState.EXPLORING
        else:
            print("逃跑失败！")
    elif parts[0] == "item" and len(parts) > 1:
        # 使用物品（第 34 章实现的背包系统）
        print(f"使用物品: {parts[1]}")
    else:
        print("战斗指令: attack / skill <名称> / item <名称> / flee")
        return GameState.COMBAT

    combat.current_turn_index = _advance_turn(combat)
    return _check_battle_end(combat, ctx)