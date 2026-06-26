import cProfile, pstats, io
from text_adventure_rpg.character import ClassType, make_character
from text_adventure_rpg.formulas import calc_damage
from text_adventure_rpg.game import load_enemy
from text_adventure_rpg.scenes import load_scene
from text_adventure_rpg.narrative import Narrator

# 采样：角色创建 + 敌人加载 + 50 轮伤害计算 + 3 场景加载 + 叙事降级
profiler = cProfile.Profile()
profiler.enable()
make_character("战士", ClassType.WARRIOR)
load_enemy("wolf")
for _ in range(50):
    calc_damage(18, 5)
for sid in ("village_gate", "forest", "deep_forest"):
    load_scene(sid)
n = Narrator(client=None)
n.narrate("battle_start", {"hero": "冒险者", "enemy": "灰狼"})
profiler.disable()

stream = io.StringIO()
stats = pstats.Stats(profiler, stream=stream)
stats.sort_stats("cumulative").print_stats(20)
print(stream.getvalue())