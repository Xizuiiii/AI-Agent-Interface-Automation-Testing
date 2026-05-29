import ast
import operator


class SearchTool:
    name = "web_search"

    def run(self, query: str) -> str:
        fixtures = {
            "deepseek": "DeepSeek 是一家提供大模型与 Chat Completion API 的 AI 公司。",
            "pytest": "Pytest 是 Python 生态中常用的自动化测试框架。",
        }
        key = query.lower()
        for word, result in fixtures.items():
            if word in key:
                return result
        return f"未找到精确结果，已记录搜索词：{query}"


class CalculatorTool:
    name = "calculator"
    _operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def run(self, expression: str) -> str:
        value = self._eval(ast.parse(expression, mode="eval").body)
        return str(value)

    def _eval(self, node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in self._operators:
            return self._operators[type(node.op)](self._eval(node.left), self._eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in self._operators:
            return self._operators[type(node.op)](self._eval(node.operand))
        raise ValueError("Only basic arithmetic expressions are allowed.")
