
@tool
def summarize_file(path: str) -> str:
    """读取文件并返回前500字符和总行数。"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        preview = "".join(lines[:10])[:500]
        return f"文件：{path}\n总行数：{len(lines)}\n前500字：\n{preview}"
    except Exception as e:
        return f"读取失败：{e}"