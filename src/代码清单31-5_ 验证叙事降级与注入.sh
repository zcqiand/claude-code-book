cd code/text-adventure-rpg && pip install -e . -q

# 1. 验证本地降级
python -c "
from text_adventure_rpg.narrative import Narrator
n = Narrator(client=None)
# 本地降级：确定性输出
assert n.narrate('battle_start', {'hero':'T','enemy':'G'}) == '[scene:battle_start|hero:T|enemy:G]'
# 相同输入 → 相同输出
a = n.narrate('scene_enter', {'hero':'T'})
b = n.narrate('scene_enter', {'hero':'T'})
assert a == b
print('[OK] 本地降级验证通过')
"

# 2. 验证注入假客户端
python -c "
from text_adventure_rpg.narrative import Narrator
class Fake:
    def generate(self, p): return 'fake narrative'
n = Narrator(client=Fake())
assert 'fake narrative' in n.narrate('battle_start', {})
print('[OK] 注入模式验证通过')
"

# 3. 跑完整 test_narrative.py
python -m pytest tests/test_narrative.py -v