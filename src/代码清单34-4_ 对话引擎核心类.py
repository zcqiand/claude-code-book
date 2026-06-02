
@dataclass
class DialogueTree:
    tree_id: str
    nodes: dict[str, DialogueNode] = field(default_factory=dict)

    def get_node(self, node_id: str) -> DialogueNode | None:
        return self.nodes.get(node_id)

class DialogueEngine:
    def __init__(self):
        self._trees: dict[str, DialogueTree] = {}

    def load_dialogue(self, data: dict) -> None:
        """从字典加载对话树"""
        tree = DialogueTree(tree_id=data["tree_id"])
        for node_data in data["nodes"]:
            choices = [
                DialogueChoice(
                    text=c["text"],
                    next_node=c["next_node"],
                    condition=c.get("condition", ""),
                )
                for c in node_data.get("choices", [])
            ]
            node = DialogueNode(
                node_id=node_data["id"],
                speaker=node_data["speaker"],
                text=node_data["text"],
                choices=choices,
                action=node_data.get("action", ""),
                is_end=node_data.get("is_end", False),
            )
            tree.nodes[node.node_id] = node
        self._trees[tree.tree_id] = tree

    def start(self, tree_id: str) -> DialogueNode | None:
        """开始一段对话，返回根节点"""
        tree = self._trees.get(tree_id)
        if tree is None:
            return None
        return tree.get_node("root")

    def choose(self, tree_id: str, node_id: str, choice_index: int,
               ctx: 'GameContext') -> DialogueNode | None:
        """处理玩家的选择，返回下一个节点"""
        tree = self._trees.get(tree_id)
        node = tree.get_node(node_id) if tree else None
        if node is None or choice_index >= len(node.choices):
            return None
        choice = node.choices[choice_index]
        return tree.get_node(choice.next_node)