
def _advance_turn(combat: CombatState) -> int:
    """推进到下一个行动者，如果一轮结束则重新排序"""
    next_idx = combat.current_turn_index + 1
    if next_idx >= len(combat.turn_order):
        combat.turn_count += 1
        # 重新排序（速度可能在战斗中变化）
        combat.turn_order.sort(key=lambda c: c.spd, reverse=True)
        return 0
    return next_idx

def _check_battle_end(combat: CombatState, ctx: GameContext) -> GameState:
    """检查战斗是否结束"""
    if ctx.player.hp <= 0:
        print("你被击败了...")
        ctx.state = GameState.GAME_OVER
        return GameState.GAME_OVER
    if all(e.hp <= 0 for e in combat.enemies):
        print("战斗胜利！")
        _grant_rewards(combat, ctx)
        return GameState.EXPLORING
    return GameState.COMBAT