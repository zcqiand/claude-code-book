def make_narrator() -> Narrator:
    client = AnthropicClient(api_key=os.getenv("ANTHROPIC_API_KEY"))
    return Narrator(client=client)