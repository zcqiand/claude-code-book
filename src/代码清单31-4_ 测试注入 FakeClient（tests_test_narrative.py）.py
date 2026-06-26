class FakeClient:
    def __init__(self):
        self.calls = []
    def generate(self, prompt: str) -> str:
        self.calls.append(prompt)
        return "test response"

def test_with_custom_client():
    fake = FakeClient()
    n = Narrator(client=fake)
    result = n.narrate("battle_start", {"hero": "冒险者"})
    assert result == "test response"
    assert len(fake.calls) == 1
    assert "battle_start" in fake.calls[0]