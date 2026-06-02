
@dataclass
class DialogueChoice:
    text: str           # 选项显示文本
    next_node: str      # 选择后跳转到的节点 ID
    condition: str = "" # 前置条件（可选），如 "has_item:herb"

@dataclass
class DialogueNode:
    node_id: str
    speaker: str        # 说话者名称
    text: str           # 对话文本
    choices: list[DialogueChoice] = field(default_factory=list)
    action: str = ""    # 节点触发动作，如 "give_item:potion"
    is_end: bool = False # 是否为终端节点