
from dataclasses import dataclass, field
from enum import Enum, auto

class NPCBehavior(Enum):
    SHOPKEEPER = auto()    # 商人：买卖物品
    QUEST_GIVER = auto()   # 任务发布者：对话触发任务
    ENEMY = auto()         # 敌对：主动攻击
    GUIDE = auto()         # 向导：提供信息

@dataclass
class NPC:
    npc_id: str
    name: str
    behavior: NPCBehavior
    dialogue_id: str         # 关联的对话树 ID
    hostile: bool = False    # 是否主动攻击
    shop_items: list[str] = field(default_factory=list)
    quest_id: str = ""       # 关联的任务 ID