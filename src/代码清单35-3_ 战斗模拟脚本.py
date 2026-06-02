
import random
from character import Character, CLASSES
from formulas import calc_damage

def simulate_battle(player_class: str, player_level: int,
                    enemy_level: int) -> dict:
    """模拟一场战斗，返回结果"""
    p_stats = CLASSES[player_class]
    player = Character(
        name="测试角色", class_id=player_class,
        level=player_level,
        hp=int(p_stats.base_hp * p_stats.hp_growth ** player_level),
        mp=int(p_stats.base_mp * p_stats.mp_growth ** player_level),
        atk=int(p_stats.base_atk * p_stats.atk_growth ** player_level),
        defense=int(p_stats.base_def * p_stats.def_growth ** player_level),
        spd=int(p_stats.base_spd * p_stats.spd_growth ** player_level),
    )
    # 简化：敌人属性按等级线性增长
    enemy = Character(
        name="史莱姆", class_id="enemy",
        level=enemy_level,
        hp=50 + enemy_level * 15,
        mp=0, atk=5 + enemy_level * 3,
        defense=3 + enemy_level * 2,
        spd=5 + enemy_level,
    )

    turns = 0
    while player.hp > 0 and enemy.hp > 0 and turns < 20:
        turns += 1
        if player.spd >= enemy.spd:
            damage = calc_damage(player.atk, enemy.defense, player.level)
            enemy.hp -= damage
            if enemy.hp <= 0:
                break
            damage = calc_damage(enemy.atk, player.defense, enemy.level)
            player.hp -= damage
        else:
            damage = calc_damage(enemy.atk, player.defense, enemy.level)
            player.hp -= damage
            if player.hp <= 0:
                break
            damage = calc_damage(player.atk, enemy.defense, player.level)
            enemy.hp -= damage

    return {"win": player.hp > 0, "turns": turns,
            "player_hp_left": max(player.hp, 0)}