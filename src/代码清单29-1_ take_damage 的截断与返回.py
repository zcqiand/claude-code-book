# 摘自 src/text_adventure_rpg/src/text_adventure_rpg/npcs.py，take_damage 核心
before = self.current_hp
self.current_hp = max(0, self.current_hp - amount)   # HP 截到 0，不出现负数
return before - self.current_hp                       # 返回实际扣减值