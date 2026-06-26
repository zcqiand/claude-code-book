# 摘自 src/text_adventure_rpg/src/text_adventure_rpg/engine.py，_act_attack 中段
player_attack = 2                                       # 徒手基线
for item_id in self.state.inventory:
    try:
        item = load_item(item_id)
    except (FileNotFoundError, ValueError):
        continue
    if item.type == "weapon":
        player_attack = max(player_attack, item.attack)  # 拾剑 → max(2, 8) = 8
        break                                            # 找到第一个武器就停