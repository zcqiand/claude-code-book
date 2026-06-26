def load_game(slot: str = "default",
              save_dir: Path | None = None) -> GameState:
    save_dir = save_dir or Path.home() / ".text-adventure-rpg" / "saves"
    path = save_dir / f"{slot}.json"
    if not path.exists():
        raise FileNotFoundError(f"存档 '{slot}' 不存在")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        raise ValueError(f"存档 '{slot}' JSON 损坏")

    version = data.get("schema_version", 0)
    if version > 1:
        raise ValueError(f"存档版本 {version} 高于当前支持的最高版本 1")

    return GameState.from_dict(data)