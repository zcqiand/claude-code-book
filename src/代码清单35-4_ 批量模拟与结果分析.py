
def run_balance_report() -> dict:
    """运行平衡性测试矩阵"""
    classes = ["warrior", "mage", "ranger"]
    player_levels = [1, 5, 10, 15, 20]
    enemy_level_offset = [0, 1, 2]  # 同级、高1级、高2级
    results = {}

    for cls in classes:
        for plv in player_levels:
            for offset in enemy_level_offset:
                elv = plv + offset
                key = f"{cls}_p{plv}_e{elv}"
                wins = 0
                total_turns = 0
                for _ in range(100):
                    r = simulate_battle(cls, plv, elv)
                    if r["win"]:
                        wins += 1
                    total_turns += r["turns"]
                results[key] = {
                    "win_rate": wins / 100,
                    "avg_turns": total_turns / 100,
                }
    return results