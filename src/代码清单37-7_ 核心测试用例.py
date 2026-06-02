
import pytest
from game_context import GameContext
from character import Character
from save_manager import save_game, load_game, SAVE_DIR

@pytest.fixture
def game_ctx() -> GameContext:
    """创建一个用于测试的游戏上下文"""
    ctx = GameContext()
    ctx.player = Character(
        name="测试勇者", class_id="warrior",
        level=5, hp=100, mp=30,
        atk=15, defense=10, spd=8,
    )
    ctx.current_room_id = "village_square"
    ctx.story_flags = {"quest_herbs_done"}
    return ctx

def test_save_load_roundtrip(game_ctx, tmp_path):
    """存档后加载，验证所有字段完整还原"""
    slot = 99  # 使用特殊槽位避免与真实存档冲突
    save_game(game_ctx, slot)

    snapshot = load_game(slot)
    assert snapshot["player"]["name"] == "测试勇者"
    assert snapshot["player"]["level"] == 5
    assert snapshot["current_room"] == "village_square"
    assert "quest_herbs_done" in snapshot["story_flags"]

    # 清理测试存档
    (SAVE_DIR / f"slot_{slot}.json").unlink(missing_ok=True)

def test_map_navigation(game_ctx):
    """测试房间导航逻辑"""
    room = game_ctx.game_map.get_room("village_square")
    assert room is not None

    # 向北走到森林
    exit_room = game_ctx.game_map.get_exit("village_square", "north")
    assert exit_room == "forest_entrance"

    # 无效方向应返回 None
    invalid = game_ctx.game_map.get_exit("village_square", "up")
    assert invalid is None