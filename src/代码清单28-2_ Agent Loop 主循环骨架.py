# 前面已检查当前场景 alive_npcs 为空才走到这三行（哥布林未清场会被拦截）
self.current_scene = load_scene(target_id)        # ① 引擎内存里的场景对象
self.state.current_scene_id = target_id           # ② 持久化层认的字段
self._spawn_scene_npcs()                          # ③ 场景即出生点：进入即重生