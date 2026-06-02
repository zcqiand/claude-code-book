
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Room:
    room_id: str
    name: str
    description: str
    danger_level: int  # 0=安全, 1=低危, 2=中危, 3=高危
    exits: dict[str, str] = field(default_factory=dict)
    # exits 格式: {"north": "forest_01", "south": "village_inn"}
    npcs: list[str] = field(default_factory=list)
    items: list[str] = field(default_factory=list)
    visited: bool = False