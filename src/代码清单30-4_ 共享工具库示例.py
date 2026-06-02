# shared_tools/search.py
from claude_code_sdk import tool

@tool(name="search_code", permissions=["fs.read"])
def search_code(query: str, directory: str = ".") -> str:
    """在代码库中搜索指定内容

    Args:
        query: 搜索关键词
        directory: 搜索目录，默认为当前目录
    """
    import subprocess
    result = subprocess.run(
        ["rg", query, directory, "--max-count", "20"],
        capture_output=True, text=True, timeout=30
    )
    return result.stdout or "未找到匹配结果"