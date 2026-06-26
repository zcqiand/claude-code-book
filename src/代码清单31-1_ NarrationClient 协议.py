from typing import Protocol, runtime_checkable

@runtime_checkable
class NarrationClient(Protocol):
    """叙事后端抽象协议。任何具备 generate(prompt) -> str 方法的对象都满足此协议。"""
    def generate(self, prompt: str) -> str: ...