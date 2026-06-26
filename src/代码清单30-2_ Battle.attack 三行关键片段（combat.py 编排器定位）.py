# 摘自 src/text-adventure-rpg/src/text_adventure_rpg/combat.py，Battle.attack 核心
dmg = calc_damage(attacker.atk, defender.def_)   # 减法 + 下限 1，确定性
defender.take_damage(dmg)                        # 直接改传入对象，Battle 不持副本
return dmg                                       # 伤害值抛给日志/UI 消费