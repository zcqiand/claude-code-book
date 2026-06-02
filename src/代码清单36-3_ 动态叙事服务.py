
import hashlib
from dataclasses import dataclass, field

@dataclass
class NarrativeRequest:
    scene_type: str        # "room" / "event" / "npc_chat"
    base_text: str         # JSON 中的静态描述
    context: dict          # 游戏上下文：等级、HP、任务状态等

@dataclass
class NarrativeCache:
    _store: dict[str, str] = field(default_factory=dict)

    def _make_key(self, req: NarrativeRequest) -> str:
        """根据请求特征生成缓存键"""
        raw = f"{req.scene_type}|{req.base_text[:50]}"
        # 只取影响描述的关键上下文字段
        for k in sorted(req.context.keys()):
            raw += f"|{k}={req.context[k]}"
        return hashlib.md5(raw.encode()).hexdigest()

    def get(self, req: NarrativeRequest) -> str | None:
        return self._store.get(self._make_key(req))

    def put(self, req: NarrativeRequest, text: str) -> None:
        self._store[self._make_key(req)] = text


class NarrativeService:
    def __init__(self, llm_call_fn=None):
        self._cache = NarrativeCache()
        self._llm_call = llm_call_fn  # 由 MCP 层注入

    def describe_room(self, room_name: str, base_desc: str,
                      ctx: 'GameContext') -> str:
        """为房间生成动态描述"""
        req = NarrativeRequest(
            scene_type="room",
            base_text=base_desc,
            context={
                "level": ctx.player.level,
                "hp_pct": ctx.player.hp // max(ctx.player.max_hp, 1),
                "visited": ctx.game_map.get_room(
                    ctx.current_room_id
                ).visited,
            },
        )
        cached = self._cache.get(req)
        if cached:
            return cached

        prompt = (
            f"你是一个奇幻 RPG 游戏的叙事者。请根据以下信息"
            f"生成一段简短的房间描述（2-3句话，不超过100字）。\n"
            f"房间：{room_name}\n"
            f"基础描述：{base_desc}\n"
            f"玩家等级：{ctx.player.level}\n"
            f"玩家状态：{'疲惫' if ctx.player.hp < ctx.player.max_hp // 3 else '精神饱满'}\n"
            f"要求：生动、有氛围感，不要重复基础描述的原话。"
        )
        result = self._generate(req, prompt)
        return result

    def describe_event(self, event_type: str, detail: str,
                       ctx: 'GameContext') -> str:
        """为事件生成动态描述"""
        req = NarrativeRequest(
            scene_type="event",
            base_text=detail,
            context={"event": event_type, "level": ctx.player.level},
        )
        cached = self._cache.get(req)
        if cached:
            return cached

        prompt = (
            f"你是奇幻 RPG 游戏的叙事者。请为以下事件生成一段"
            f"简短的动态描述（1-2句话，不超过60字）。\n"
            f"事件类型：{event_type}\n"
            f"详情：{detail}\n"
            f"要求：简洁有力，有画面感。"
        )
        return self._generate(req, prompt)

    def _generate(self, req: NarrativeRequest, prompt: str) -> str:
        """调用 LLM 或返回降级文本"""
        if self._llm_call:
            try:
                text = self._llm_call(prompt)
                self._cache.put(req, text)
                return text
            except Exception:
                pass  # 降级到静态文本
        return req.base_text  # 无 LLM 时的降级方案