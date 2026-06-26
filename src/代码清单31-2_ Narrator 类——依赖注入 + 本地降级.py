class Narrator:
    def __init__(self, client: NarrationClient | None = None) -> None:
        self._client = client

    def narrate(self, scene: str, context: dict) -> str:
        if self._client is not None:
            prompt = self._build_prompt(scene, context)
            return self._client.generate(prompt)
        return self._fallback(scene, context)  # 默认安全：零网络、确定性

    @staticmethod
    def _fallback(scene: str, context: dict) -> str:
        parts = [f"scene:{scene}"]
        for key, value in context.items():
            parts.append(f"{key}:{value}")
        return "[" + "|".join(parts) + "]"