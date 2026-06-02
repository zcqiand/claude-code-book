
def load_game(slot: int = 1) -> dict:
    """从指定槽位加载存档快照"""
    filepath = SAVE_DIR / f"slot_{slot}.json"
    if not filepath.exists():
        raise FileNotFoundError(f"存档槽位 {slot} 不存在")

    snapshot = json.loads(filepath.read_text(encoding="utf-8"))
    version = snapshot.get("version", "1.0")

    # 版本迁移：如果存档版本低于当前版本，补全缺失字段
    if version < "1.1":
        # 1.0 存档没有 story_flags，补一个空列表
        snapshot.setdefault("story_flags", [])
    if version < "1.2":
        # 1.1 存档没有 visited_rooms，补一个空列表
        snapshot.setdefault("visited_rooms", [])

    return snapshot