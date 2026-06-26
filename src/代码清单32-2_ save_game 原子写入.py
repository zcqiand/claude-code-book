import tempfile, os, json
from pathlib import Path

def save_game(state: GameState, slot: str = "default",
              save_dir: Path | None = None) -> Path:
    save_dir = save_dir or Path.home() / ".text-adventure-rpg" / "saves"
    save_dir.mkdir(parents=True, exist_ok=True)

    fd, tmp = tempfile.mkstemp(suffix=".tmp", dir=save_dir)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(state.to_dict(), f, ensure_ascii=False, indent=2)
    except Exception:
        os.unlink(tmp)  # 写入失败 → 清理临时文件
        raise
    target = save_dir / f"{slot}.json"
    os.replace(tmp, target)  # 原子替换：POSIX + Windows 都保证原子性
    return target