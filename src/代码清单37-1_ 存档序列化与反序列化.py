
import json
from datetime import datetime
from pathlib import Path

SAVE_VERSION = "1.2"
SAVE_DIR = Path("saves")

def save_game(ctx: 'GameContext', slot: int = 1) -> str:
    """将当前游戏状态保存到指定槽位"""
    SAVE_DIR.mkdir(exist_ok=True)
    snapshot = {
        "version": SAVE_VERSION,
        "timestamp": datetime.now().isoformat(),
        "player": _serialize_player(ctx.player),
        "current_room": ctx.current_room_id,
        "inventory": dict(ctx.inventory.items),
        "equipment": dict(ctx.inventory.equipment),
        "story_flags": list(ctx.story_flags),
        "visited_rooms": [
            rid for rid, room in ctx.game_map.rooms.items()
            if room.visited
        ],
    }
    filepath = SAVE_DIR / f"slot_{slot}.json"
    filepath.write_text(
        json.dumps(snapshot, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return str(filepath)