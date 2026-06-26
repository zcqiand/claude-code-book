cd code/text-adventure-rpg && pip install -e . -q

# 1. 性能分析
python tests/test_profile.py

# 2. 验证入口命令
which text-rpg && text-rpg <<< "quit"
which text-full-rpg && text-full-rpg <<< "1\nquit"

# 3. 冒烟验证
python tests/test_smoke.py