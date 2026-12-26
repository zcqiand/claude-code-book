# nightly_patrol.py —— 无人值守批量巡检脚本（教学直写）
import os, json, time
from claude_code_sdk import Agent, tool
from patrol_config import PATROL_ITEMS, LIMITS  # 巡检清单与止损四线，见清单 39-1

@tool
def send_probe(fn_id: str, scenario: str) -> str:
    """对指定巡检项发起一次越权模拟请求，返回实际状态码。

    只接受巡检清单内的功能编号，清单之外一律拒绝。
    """
    target = next((i for i in PATROL_ITEMS if i["fn"] == fn_id), None)
    if target is None:
        return "权限拒绝：该功能编号不在巡检清单内"      # 白名单外一律拒
    status = do_request(target, scenario,
                        token=os.environ["PATROL_TOKEN"])  # 凭据只经环境变量注入
    return json.dumps({"fn_id": fn_id, "status": status})

def judge(item, status):
    """断言：越权访问必须被拒。裁决权在断言，不在代理自评。"""
    return status == item["reject_with"]

def run_patrol():
    started, fails, report = time.time(), 0, []
    agent = Agent(
        model="claude-sonnet-4-6",
        tools=[send_probe],                      # 只注册巡检用得到的工具
        system_prompt=("你是无人值守巡检代理。逐项调用 send_probe 执行清单，"
                       "只发请求、只报状态码；不改文件、不做清单外的任何操作。"),
        max_turns=LIMITS["max_turns"],           # 止损线一：轮次上限
    )
    for item in PATROL_ITEMS:
        if time.time() - started > LIMITS["max_seconds"]:   # 止损线三：超时即停
            report.append({"fn": item["fn"], "verdict": "未巡", "why": "整轮超时"})
            break
        answer = agent.run(f'巡检 {item["fn"]} {item["name"]}：{item["probe"]}')
        status = parse_status(answer.output)
        green = judge(item, status)
        report.append({"fn": item["fn"], "name": item["name"],
                       "status": status, "verdict": "绿" if green else "红"})
        fails = 0 if green else fails + 1
        if fails >= LIMITS["max_fails"]:                    # 止损线二：失败阈值
            report.append({"verdict": "中止", "why": "连续判红达阈值"})
            break
        # session_cost 为示意封装，实收走第 25 章 CostTracker 口径
        if session_cost(agent) > LIMITS["max_cost_usd"]:    # 止损线四：花费上限
            report.append({"verdict": "中止", "why": "花费触顶"})
            break
    write_report(report, started)                # 退出纪律：先写完报告再退