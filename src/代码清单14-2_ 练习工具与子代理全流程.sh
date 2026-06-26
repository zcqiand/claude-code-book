
# 步骤 1：体验日常六件套
claude
# 在 REPL 中依次输入：
# "用 Glob 列出所有 .py 文件" → 看文件列表
# "用 Grep 搜 'def main' 在哪些文件" → 看匹配位置
# "用 Read 读第一个匹配文件的前 30 行" → 看内容
# 对比：让 Claude 用 Bash 跑 find/cat/grep → 感受权限框差异

# 步骤 2：让 Explore 子代理跑一个搜索任务
# "请用 Explore 子代理（'medium'模式）在整个代码库里找出所有 TODO 注释，
#  只回传文件名 + TODO 内容的列表"

# 步骤 3：在 plan mode 让 Plan 子代理介入
# Shift+Tab 切到 plan mode
# "帮我设计一个方案：给所有模块加上 logger，
#  请先读现有代码了解结构再出方案"

# 步骤 4：让 general-purpose 做"既探索又改"
# "请用 general-purpose 子代理：
#  找出项目里所有 console.log，替换成 logger.debug，
#  完成后只汇报改了几处、跳过几处"