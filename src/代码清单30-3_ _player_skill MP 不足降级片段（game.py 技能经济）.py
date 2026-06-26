# 摘自 src/text-adventure-rpg/src/text_adventure_rpg/game.py，_player_skill 关键分支
cost = calc_mp_cost(SKILL_BASE_COST, SKILL_COST_MULTIPLIER)   # = max(0, round(10*1.0)) = 10
if player.mp < cost:
    return "（法力不足：技能降级为普通攻击。）\n" + _player_attack(battle, player, enemy)
player.mp -= cost
skill_atk = player.atk + SKILL_BONUS_ATK                       # SKILL_BONUS_ATK=12
dmg = calc_damage(skill_atk, enemy.def_)                      # 技能伤害 = calc_damage(atk+12, def_)