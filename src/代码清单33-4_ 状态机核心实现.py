
from enum import Enum, auto

class GameState(Enum):
    EXPLORING = auto()
    COMBAT = auto()
    MENU = auto()
    DIALOGUE = auto()
    GAME_OVER = auto()

@dataclass
class GameContext:
    current_room_id: str
    player: 'Character'
    game_map: GameMap
    state: GameState = GameState.EXPLORING

class StateMachine:
    def __init__(self):
        self._handlers: dict[GameState, callable] = {}

    def register(self, state: GameState, handler: callable) -> None:
        """注册状态处理函数"""
        self._handlers[state] = handler

    def process(self, ctx: GameContext, user_input: str) -> GameState:
        """根据当前状态调用对应的处理函数"""
        handler = self._handlers.get(ctx.state)
        if handler is None:
            raise ValueError(f"未注册的状态: {ctx.state}")
        return handler(ctx, user_input)