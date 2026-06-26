def test_save_load_roundtrip(tmp_path):
    original = GameState(current_scene_id="forest", player_hp=30, inventory=["sword"])
    save_game(original, slot="test", save_dir=tmp_path)
    restored = load_game(slot="test", save_dir=tmp_path)
    assert restored.current_scene_id == "forest"
    assert restored.player_hp == 30
    assert restored.inventory == ["sword"]

def test_auto_checkpoint_rotation(tmp_path):
    state = GameState(current_scene_id="forest", player_hp=30, inventory=[])
    for turn in range(6):
        auto_checkpoint(state, turn_index=turn, save_dir=tmp_path)
    slots = list(tmp_path.glob("autosave-*.json"))
    assert len(slots) == 3  # 6 次调用，仍然只有 3 个槽位