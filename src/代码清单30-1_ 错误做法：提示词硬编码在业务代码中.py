# ❌ 提示词散落在各处，无法统一管理和版本追踪
async def review_code(code: str):
    agent = Agent(
        model="claude-sonnet-4-6",
        system_prompt="你是一个代码审查专家。请检查以下代码的安全性和可维护性。"
                      "输出格式：先给出总体评分（1-10），然后列出具体问题。"
                      "注意：必须使用中文回复。不要遗漏任何安全风险。"
                      "如果代码超过500行，请分段审查。",
        tools=[read_file, search_code],
    )
    return await agent.run(code)