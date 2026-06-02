
def test_combat_damage_calculation():
    """测试伤害计算公式"""
    from formulas import calc_damage
    # 10 级战士攻击力 15 对防御力 8 的敌人
    damage = calc_damage(atk=15, defense=8, level=10)
    assert damage > 0, "伤害应该大于 0"
    assert damage < 100, "单次伤害不应超过 100（同等级场景）"

def test_story_branch_selection():
    """测试剧情分支：根据 story_flags 选择不同路径"""
    ctx = GameContext()
    ctx.story_flags = set()

    # 没有完成任务时，应该走默认分支
    branch = get_story_branch(ctx, "village_elder_quest")
    assert branch == "quest_not_started"

    # 完成任务后，应该走完成分支
    ctx.story_flags.add("quest_herbs_done")
    branch = get_story_branch(ctx, "village_elder_quest")
    assert branch == "quest_completed"