
import json
from pathlib import Path

@dataclass
class GameMap:
    rooms: dict[str, Room] = field(default_factory=dict)
    start_room_id: str = ""

    def load_from_file(self, filepath: str) -> None:
        """从 JSON 文件加载地图数据"""
        data = json.loads(Path(filepath).read_text(encoding="utf-8"))
        self.start_room_id = data["start_room"]
        for room_data in data["rooms"]:
            room = Room(
                room_id=room_data["id"],
                name=room_data["name"],
                description=room_data["description"],
                danger_level=room_data["danger_level"],
                exits=room_data.get("exits", {}),
                npcs=room_data.get("npcs", []),
                items=room_data.get("items", []),
            )
            self.rooms[room.room_id] = room

    def get_room(self, room_id: str) -> Optional[Room]:
        """根据 ID 获取房间"""
        return self.rooms.get(room_id)

    def get_exit(self, room_id: str, direction: str) -> Optional[str]:
        """获取指定方向的相邻房间 ID"""
        room = self.get_room(room_id)
        if room is None:
            return None
        return room.exits.get(direction)