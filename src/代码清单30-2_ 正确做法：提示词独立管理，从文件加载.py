import importlib.resources as pkg_resources
from pathlib import Path

def load_prompt(name: str) -> str:
    """从团队提示词库加载指定提示词"""
    prompt_path = Path("prompts") / f"{name}.md"
    return prompt_path.read_text(encoding="utf-8")

async def review_code(code: str):
    agent = Agent(
        model="claude-sonnet-4-6",
        system_prompt=load_prompt("code-review"),
        tools=[read_file, search_code],
    )
    return await agent.run(code)