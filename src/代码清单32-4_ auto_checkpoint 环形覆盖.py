AUTOSAVE_ROTATION_SIZE = 3
AUTOSAVE_SLOT_PREFIX = "autosave-"

def auto_checkpoint(state: GameState, turn_index: int,
                    save_dir: Path | None = None) -> Path | None:
    slot = f"{AUTOSAVE_SLOT_PREFIX}{turn_index % AUTOSAVE_ROTATION_SIZE}"
    try:
        return save_game(state, slot=slot, save_dir=save_dir)
    except Exception as e:
        print(f"[自动存档] 写入失败: {e}")
        return None  # 存档失败不中断游戏