
def handle_exploring(ctx: GameContext, user_input: str) -> GameState:
    """处理探索状态的玩家输入"""
    directions = {"north", "south", "east", "west"}
    parts = user_input.strip().lower().split()

    if parts[0] in directions:
        target_id = ctx.game_map.get_exit(ctx.current_room_id, parts[0])
        if target_id is None:
            print("这个方向没有路。")
        else:
            ctx.current_room_id = target_id
            room = ctx.game_map.get_room(target_id)
            if not room.visited:
                print(f"\n【新区域发现】{room.name}")
                room.visited = True
            print(f"\n{room.name}")
            print(room.description)
            # 检查是否遇到敌人（随机触发）
            if room.danger_level > 0:
                import random
                if random.random() < room.danger_level * 0.2:
                    print("\n出现了敌人！")
                    return GameState.COMBAT
        return GameState.EXPLORING

    elif parts[0] == "look":
        room = ctx.game_map.get_room(ctx.current_room_id)
        print(f"\n{room.name}")
        print(room.description)
        if room.exits:
            exits_str = ", ".join(room.exits.keys())
            print(f"可用出口: {exits_str}")
        return GameState.EXPLORING

    elif parts[0] == "menu":
        return GameState.MENU

    else:
        print("未知命令。输入方向(north/south/east/west)、look 或 menu。")
        return GameState.EXPLORING