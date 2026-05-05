import re
import json
from pathlib import Path
from datetime import datetime

from tools import calculator_tool, file_reader_tool
from llm import ask_llm


def plan_tool_call_with_llm(user_input: str) -> dict:
    """
    使用 LLM 生成结构化工具调用计划。
    返回格式：
    {
        "tool": "calculator" / "file_reader" / "llm",
        "input": "工具输入参数"
    }
    """

    prompt = f"""
你是一个 AI Agent 的工具调用规划器。

你需要根据用户输入，选择一个最合适的工具，并提取工具需要的输入参数。

可选工具只有三个：

1. calculator
用途：数学计算
输入参数：可以被 Python eval 计算的数学表达式
例子：
用户输入：calculate 23 * 17
输出：{{"tool": "calculator", "input": "23 * 17"}}

用户输入：帮我算一下 88 除以 4
输出：{{"tool": "calculator", "input": "88 / 4"}}

2. file_reader
用途：读取本地 txt 文件
输入参数：文件路径
例子：
用户输入：read data/note.txt
输出：{{"tool": "file_reader", "input": "data/note.txt"}}

用户输入：读取 note.txt
输出：{{"tool": "file_reader", "input": "data/note.txt"}}

3. llm
用途：普通问答、解释、总结、聊天
输入参数：用户原始问题
例子：
用户输入：请解释什么是 AI Agent
输出：{{"tool": "llm", "input": "请解释什么是 AI Agent"}}

用户输入：
{user_input}

请严格只输出 JSON，不要输出任何解释。
JSON 格式必须是：
{{"tool": "...", "input": "..."}}
"""

    raw_output = ask_llm(prompt).strip()

    try:
        plan = json.loads(raw_output)

        tool = plan.get("tool", "llm")
        tool_input = plan.get("input", user_input)

        if tool not in ["calculator", "file_reader", "llm"]:
            tool = "llm"
            tool_input = user_input

        return {
            "tool": tool,
            "input": tool_input
        }

    except Exception:
        # 如果 LLM 没有返回合法 JSON，就默认走普通 LLM 回答
        return {
            "tool": "llm",
            "input": user_input
        }

def save_agent_history(user_input: str, plan: dict, result: str):
    """
    保存每一次 Agent 执行记录到 JSONL 文件。
    """

    project_root = Path(__file__).resolve().parent.parent
    output_dir = project_root / "outputs"
    output_dir.mkdir(exist_ok=True)

    history_file = output_dir / "agent_history.jsonl"

    record = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "user_input": user_input,
        "tool": plan.get("tool"),
        "tool_input": plan.get("input"),
        "result": result
    }

    with open(history_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def run_agent(user_input: str) -> str:
    """
    Agent 主函数。
    先让 LLM 生成工具调用计划，再由 Python 执行工具。
    最后保存执行历史。
    """

    plan = plan_tool_call_with_llm(user_input)

    tool_name = plan["tool"]
    tool_input = plan["input"]

    if tool_name == "calculator":
        tool_result = calculator_tool(tool_input)

        final_result = (
            f"工具调用计划：\n{json.dumps(plan, ensure_ascii=False, indent=2)}\n\n"
            f"工具结果：\n{tool_result}"
        )

    elif tool_name == "file_reader":
        tool_result = file_reader_tool(tool_input)

        final_result = (
            f"工具调用计划：\n{json.dumps(plan, ensure_ascii=False, indent=2)}\n\n"
            f"工具结果：\n{tool_result}"
        )

    else:
        prompt = f"""
你是一个简单的 AI Agent 助手。

用户任务：
{tool_input}

请根据用户任务给出清晰、简洁的回答。
"""
        answer = ask_llm(prompt)

        final_result = (
            f"工具调用计划：\n{json.dumps(plan, ensure_ascii=False, indent=2)}\n\n"
            f"模型回答：\n{answer}"
        )

    save_agent_history(user_input, plan, final_result)

    return final_result
def main():
    print("Mini Agent System 已启动")
    print("你可以输入计算任务、文件读取任务或普通问题。")
    print("输入 exit / quit / q 退出。")

    while True:
        user_input = input("\n请输入任务: ").strip()

        if user_input.lower() in ["exit", "quit", "q"]:
            print("已退出 Mini Agent System。")
            break

        if not user_input:
            print("输入不能为空，请重新输入。")
            continue

        result = run_agent(user_input)

        print("\n" + "=" * 50)
        print("Agent 输出：")
        print(result)


if __name__ == "__main__":
    main()