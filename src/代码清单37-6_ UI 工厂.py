
def create_ui(mode: str = "terminal") -> GameUI:
    """根据模式创建对应的 UI 实例"""
    if mode == "terminal":
        return TerminalUI()
    elif mode == "web":
        return WebUI()
    else:
        raise ValueError(f"不支持的 UI 模式: {mode}")