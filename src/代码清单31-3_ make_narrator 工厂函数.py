def make_narrator() -> Narrator:
    """默认本地降级；需要 LLM 时改为 Narrator(client=AnthropicClient(...))"""
    return Narrator(client=None)