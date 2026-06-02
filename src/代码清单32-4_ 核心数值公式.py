
import random
import math

def calc_damage(atk: int, defense: int, level: int) -> int:
    """计算物理伤害"""
    base = atk * 2 - defense
    variance = random.uniform(0.85, 1.15)  # ±15% 随机波动
    level_bonus = 1 + level * 0.02  # 每级 +2% 伤害
    damage = int(base * variance * level_bonus)
    return max(damage, 1)  # 最低伤害为 1

def calc_mp_cost(skill_base_cost: int, level: int) -> int:
    """计算技能 MP 消耗"""
    return max(int(skill_base_cost * (1 + level * 0.01)), 1)