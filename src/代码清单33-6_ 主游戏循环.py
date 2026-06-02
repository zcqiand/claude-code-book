
def run_game(ctx: GameContext) -> None:
    """游戏主循环"""
    sm = StateMachine()
    sm.register(GameState.EXPLORING, handle_exploring)
    # 其他状态的处理函数在后续章节中注册
    # sm.register(GameState.COMBAT, handle_combat)
    # sm.register(GameState.MENU, handle_menu)

    room = ctx.game_map.get_room(ctx.current_room_id)
    print(f"\n{room.name}")
    print(room.description)

    while ctx.state != GameState.GAME_OVER:
        user_input = input("\n> ")
        new_state = sm.process(ctx, user_input)
        ctx.state = new_state

    print("\n游戏结束。")