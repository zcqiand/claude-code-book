
def handle_dialogue(ctx: 'GameContext', user_input: str) -> 'GameState':
    """处理 DIALOGUE 状态的玩家输入"""
    if not hasattr(ctx, 'current_dialogue') or ctx.current_dialogue is None:
        return GameState.EXPLORING

    tree_id, node_id = ctx.current_dialogue
    engine = ctx.dialogue_engine

    if user_input.strip().lower() == "exit":
        ctx.current_dialogue = None
        return GameState.EXPLORING

    try:
        choice_idx = int(user_input.strip()) - 1
    except ValueError:
        print("请输入选项编号，或输入 exit 退出对话。")
        return GameState.DIALOGUE

    next_node = engine.choose(tree_id, node_id, choice_idx, ctx)
    if next_node is None:
        print("无效的选择。")
        return GameState.DIALOGUE

    # 执行节点动作
    if next_node.action:
        _execute_dialogue_action(ctx, next_node.action)

    # 渲染下一个节点
    if next_node.is_end:
        print(f"\n{next_node.speaker}：{next_node.text}")
        ctx.current_dialogue = None
        return GameState.EXPLORING

    _render_node(next_node, ctx)
    ctx.current_dialogue = (tree_id, next_node.node_id)
    return GameState.DIALOGUE