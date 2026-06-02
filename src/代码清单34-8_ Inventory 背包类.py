
MAX_SLOTS = 20  # 背包最大容量

@dataclass
class Inventory:
    items: dict[str, int] = field(default_factory=dict)
    # 键: item_id, 值: 数量
    equipment: dict[str, str] = field(default_factory=dict)
    # 键: 槽位名("weapon"/"armor"), 值: item_id

    def add(self, item_id: str, count: int = 1) -> bool:
        """添加物品到背包，返回是否成功"""
        if len(self.items) >= MAX_SLOTS and item_id not in self.items:
            print("背包已满！")
            return False
        self.items[item_id] = self.items.get(item_id, 0) + count
        return True

    def remove(self, item_id: str, count: int = 1) -> bool:
        """从背包移除物品，返回是否成功"""
        current = self.items.get(item_id, 0)
        if current < count:
            return False
        self.items[item_id] = current - count
        if self.items[item_id] <= 0:
            del self.items[item_id]
        return True

    def use(self, item_id: str, player: 'Character',
            item_registry: dict) -> bool:
        """使用消耗品，应用效果后移除"""
        item = item_registry.get(item_id)
        if item is None or item.item_type != ItemType.CONSUMABLE:
            return False
        for stat, value in item.effect.items():
            current = getattr(player, stat, 0)
            setattr(player, stat, current + value)
        self.remove(item_id)
        print(f"使用了 {item.name}。")
        return True

    def equip(self, item_id: str, slot: str,
              item_registry: dict) -> bool:
        """装备物品到指定槽位"""
        item = item_registry.get(item_id)
        if item is None:
            return False
        # 如果该槽位已有装备，先卸下
        if slot in self.equipment:
            old_id = self.equipment[slot]
            self.add(old_id)
        self.equipment[slot] = item_id
        self.remove(item_id)
        print(f"装备了 {item.name}。")
        return True