
class ItemType(Enum):
    WEAPON = auto()      # 武器：装备后增加 ATK
    ARMOR = auto()       # 护甲：装备后增加 DEF
    CONSUMABLE = auto()  # 消耗品：使用后消失，如药水
    QUEST = auto()       # 任务物品：不能使用，用于交付任务
    MISC = auto()        # 杂项：装饰性或剧情物品

@dataclass
class Item:
    item_id: str
    name: str
    item_type: ItemType
    description: str
    effect: dict[str, int] = field(default_factory=dict)
    # 效果格式: {"hp": 50, "mp": 20} 或 {"atk": 5}
    sell_price: int = 0
    stackable: bool = False  # 是否可堆叠（如药水）