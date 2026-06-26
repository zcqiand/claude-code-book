# 摘自 src/text_adventure_rpg/src/text_adventure_rpg/__main__.py，main() 骨架
while True:
    raw = input("\n> ")                       # 读玩家输入
    action, argument = engine.plan(raw)       # 规划：解析成意图对
    if action in {"save", "saves"} or raw.startswith("load "):
        ...                                   # 元指令在循环层分流（不进 engine.act）
        continue
    before_hp = engine.state.player_hp        # 执行前快照，留给 verify
    result = engine.act(action, argument)     # 执行：改状态，返回 TurnResult
    notes = engine.verify(before_hp=before_hp)# 校验：HP 归零宣布失败
    if result.quit or engine.state.player_hp <= 0:
        break