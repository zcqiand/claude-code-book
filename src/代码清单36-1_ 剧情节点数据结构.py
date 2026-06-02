
from dataclasses import dataclass, field
from typing import Optional
import json
from pathlib import Path

@dataclass
class StoryChoice:
    text: str              # 选项显示文本
    next_node: str         # 选择后跳转到的节点 ID
    condition: str = ""    # 前置条件，如 "flag:trust_shadow"
    set_flags: list[str] = field(default_factory=list)
    # 选择后设置的标记，如 ["trust_shadow", "shadow_path"]

@dataclass
class StoryNode:
    node_id: str
    title: str             # 剧情标题，如 "暗影使者的提议"
    narrative: str         # 叙事文本
    choices: list[StoryChoice] = field(default_factory=list)
    trigger_event: str = ""  # 触发的游戏事件，如 "unlock_skill:shadow_strike"
    is_end: bool = False