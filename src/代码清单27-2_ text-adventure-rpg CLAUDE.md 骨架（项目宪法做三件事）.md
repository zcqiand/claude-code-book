# text-adventure-rpg — Claude Code 项目级上下文

## 技术栈
- Python 3.10+
- 标准库优先；外部依赖仅 pytest（开发）
- 存档 ~/.text-adventure-rpg/saves/

## 编码约定（4 条）
- 零伪代码：禁止 ... / pass / TODO 占位
- 数据驱动：场景/物品/NPC 从 data/ 加载
- 错误处理：捕获 FileNotFoundError 与 json.JSONDecodeError
- 存档原子性：先写临时文件再 os.replace

## 危险操作（需用户二次确认）
- 删存档 / 改 data/ JSON / 改 engine.py 核心战斗循环