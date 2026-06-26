cd code/text-adventure-rpg && pip install -e . -q

# 跑存档完整测试
python -m pytest tests/test_persistence.py -v

# 手动验证存档原子写入
python -c "
from text_adventure_rpg.persistence import save_game, load_game, GameState
from pathlib import Path
d = Path('/tmp/test-saves')
s = GameState('forest', 30, [])
save_game(s, 'alpha', save_dir=d)
r = load_game('alpha', save_dir=d)
assert r.current_scene_id == 'forest'
print('[OK] 手动验证通过')
"

# 验证 auto_checkpoint 槽位轮转
python -c "
from text_adventure_rpg.persistence import auto_checkpoint, GameState
from pathlib import Path
d = Path('/tmp/test-ac')
s = GameState('forest', 30, [])
for i in range(6):
    auto_checkpoint(s, i, save_dir=d)
slots = sorted(d.glob('autosave-*.json'))
assert len(slots) == 3
print('[OK] 槽位轮转验证通过')
"