
def check_npc_interaction(ctx: 'GameContext', npc_id: str) -> str:
    """检查 NPC 交互类型，返回对应的状态变更"""
    npc = ctx.npc_registry.get(npc_id)
    if npc is None:
        return "none"

    if npc.behavior == NPCBehavior.ENEMY:
        print(f"\n{npc.name} 向你发起了攻击！")
        return "combat"
    elif npc.behavior == NPCBehavior.SHOPKEEPER:
        print(f"\n{npc.name}：欢迎光临，看看有什么需要的吧。")
        return "dialogue"
    elif npc.behavior == NPCBehavior.QUEST_GIVER:
        print(f"\n{npc.name} 有话想对你说。")
        return "dialogue"
    else:
        print(f"\n{npc.name}：你好，旅行者。")
        return "dialogue"