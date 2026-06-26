
# 在项目根目录运行
python agent.py "找出所有包含密码相关逻辑的代码"

# 观察输出中的代理循环记录
# 你应该能看到：search_code → 发现3个文件 → read_file(文件1) → read_file(文件2，被拒绝) → 输出结果