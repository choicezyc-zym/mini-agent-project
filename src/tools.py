from pathlib import Path


def calculator_tool(expression: str) -> str:
    """
    一个简单的计算器工具。
    输入数学表达式，返回计算结果。
    例如：2 + 3 * 4
    """

    try:
        # 只允许基础数学字符，避免执行危险代码
        allowed_chars = "0123456789+-*/(). %"

        for char in expression:
            if char not in allowed_chars:
                return "计算失败：表达式中包含不允许的字符。"

        result = eval(expression)

        return f"计算结果：{expression} = {result}"

    except Exception as e:
        return f"计算失败：{e}"


def file_reader_tool(file_path: str) -> str:
    """
    一个简单的文件读取工具。
    输入 txt 文件路径，返回文件内容。
    """

    try:
        path = Path(file_path)

        # 如果用户输入的是相对路径，就自动从项目根目录开始找
        if not path.is_absolute():
            project_root = Path(__file__).resolve().parent.parent
            path = project_root / file_path

        if not path.exists():
            return f"文件读取失败：文件不存在：{path}"

        if not path.is_file():
            return f"文件读取失败：这不是一个文件：{path}"

        content = path.read_text(encoding="utf-8")

        return f"文件内容：\n{content}"

    except Exception as e:
        return f"文件读取失败：{e}"
