
@tool
def read_file(path: str) -> str:
    """读取指定路径的文件内容。"""
    # 权限检查：只允许读取项目目录内的文件
    import os
    project_root = os.getcwd()
    abs_path = os.path.abspath(path)
    if not abs_path.startswith(project_root):
        return f"权限拒绝：只能读取项目目录内的文件，收到路径：{path}"

    # 安全检查：禁止读取敏感文件
    sensitive_files = [".env", "credentials.json", "id_rsa", ".git/config"]
    filename = os.path.basename(abs_path)
    if filename in sensitive_files:
        return f"权限拒绝：不允许读取敏感文件 {filename}"

    try:
        with open(abs_path, "r", encoding="utf-8") as f:
            content = f.read()
        # 大小检查：超过 100KB 的文件截断
        if len(content) > 100000:
            return content[:100000] + f"\n\n... [文件过大，已截断，总长度 {len(content)} 字符]"
        return content
    except FileNotFoundError:
        return f"文件不存在：{path}"
    except PermissionError:
        return f"系统权限不足，无法读取：{path}"
    except Exception as e:
        return f"读取失败：{e}"