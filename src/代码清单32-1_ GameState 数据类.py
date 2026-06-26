@dataclass
class GameState:
    current_scene_id: str
    player_hp: int
    inventory: list[str]

    def to_dict(self) -> dict:
        return {
            "current_scene_id": self.current_scene_id,
            "player_hp": self.player_hp,
            "inventory": self.inventory,
            "schema_version": 1,  # 版本号：存档系统的必修课
        }