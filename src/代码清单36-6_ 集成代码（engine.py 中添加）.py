
def init_narrative(ctx: 'GameContext') -> None:
    """初始化动态叙事服务"""
    mcp_client = MCPNarrativeClient("http://127.0.0.1:8765")
    if mcp_client.check_available():
        print("[叙事] LLM 服务已连接，动态叙事已启用。")
    else:
        print("[叙事] LLM 服务不可用，使用静态描述。")

    ctx.narrative = NarrativeService(llm_call_fn=mcp_client.generate)