
@dataclass
class StoryState:
    current_node: str = "prologue"
    flags: set[str] = field(default_factory=set)
    history: list[str] = field(default_factory=list)
    # 记录玩家经过的所有节点 ID，用于回溯和存档

class StoryEngine:
    def __init__(self):
        self._nodes: dict[str, StoryNode] = {}

    def load(self, filepath: str) -> None:
        """从 JSON 文件加载剧情节点"""
        data = json.loads(Path(filepath).read_text(encoding="utf-8"))
        for nd in data["story_nodes"]:
            choices = [
                StoryChoice(
                    text=c["text"],
                    next_node=c["next_node"],
                    condition=c.get("condition", ""),
                    set_flags=c.get("set_flags", []),
                )
                for c in nd.get("choices", [])
            ]
            node = StoryNode(
                node_id=nd["id"],
                title=nd["title"],
                narrative=nd["narrative"],
                choices=choices,
                trigger_event=nd.get("trigger_event", ""),
                is_end=nd.get("is_end", False),
            )
            self._nodes[node.node_id] = node

    def get_available_choices(
        self, state: StoryState
    ) -> list[tuple[int, StoryChoice]]:
        """返回当前节点中满足条件的可用选项"""
        node = self._nodes.get(state.current_node)
        if node is None:
            return []
        available = []
        for idx, choice in enumerate(node.choices):
            if self._check_condition(choice.condition, state.flags):
                available.append((idx, choice))
        return available

    def choose(
        self, state: StoryState, choice_index: int
    ) -> Optional[StoryNode]:
        """处理玩家选择，更新状态，返回下一个节点"""
        available = self.get_available_choices(state)
        match = [p for p in available if p[0] == choice_index]
        if not match:
            return None
        _, choice = match[0]
        # 设置标记并推进
        state.flags.update(choice.set_flags)
        state.history.append(state.current_node)
        state.current_node = choice.next_node
        next_node = self._nodes.get(choice.next_node)
        if next_node and next_node.trigger_event:
            self._fire_event(next_node.trigger_event)
        return next_node

    def _check_condition(self, cond: str, flags: set[str]) -> bool:
        """检查条件是否满足，空字符串视为无条件"""
        if not cond:
            return True
        parts = cond.split(":")
        if parts[0] == "flag":
            return parts[1] in flags
        return False

    def _fire_event(self, event: str) -> None:
        """触发游戏事件（由外部注册的回调处理）"""
        print(f"[事件触发] {event}")

    def save_state(self, state: StoryState, filepath: str) -> None:
        """保存剧情状态到文件"""
        data = {
            "current_node": state.current_node,
            "flags": sorted(state.flags),
            "history": state.history,
        }
        Path(filepath).write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def load_state(self, filepath: str) -> StoryState:
        """从文件恢复剧情状态"""
        data = json.loads(Path(filepath).read_text(encoding="utf-8"))
        return StoryState(
            current_node=data["current_node"],
            flags=set(data["flags"]),
            history=data.get("history", []),
        )