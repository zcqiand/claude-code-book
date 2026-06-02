
import cProfile
import pstats
import io

def profile_game_session():
    """分析一局游戏的性能"""
    profiler = cProfile.Profile()
    profiler.enable()

    # 模拟一局游戏：探索 20 个房间 + 5 场战斗
    from game_map import GameMap
    from engine import GameContext, GameState, StateMachine, handle_exploring
    game_map = GameMap()
    game_map.load_from_file("data/rooms.json")

    profiler.disable()
    stream = io.StringIO()
    stats = pstats.Stats(profiler, stream=stream)
    stats.sort_stats("cumulative")
    stats.print_stats(20)
    print(stream.getvalue())