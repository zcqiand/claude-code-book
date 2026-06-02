# ❌ 错误：一个文件读取工具申请了所有权限
@tool(name="read_config", permissions=["fs.read", "fs.write", "net.access", "shell.exec"])
def read_config(path: str) -> str:
    """读取配置文件"""
    return Path(path).read_text()

# ✅ 正确：只声明实际需要的权限
@tool(name="read_config", permissions=["fs.read"])
def read_config(path: str) -> str:
    """读取配置文件"""
    return Path(path).read_text()