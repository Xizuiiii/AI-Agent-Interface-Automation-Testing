import re

from .schemas import AgentResponse, ToolCall
from .tools import CalculatorTool, SearchTool


class TaskAgent:
    """A lightweight task agent used to verify tool-call behavior."""

    def __init__(self, search_tool: SearchTool | None = None, calculator_tool: CalculatorTool | None = None):
        self.search_tool = search_tool or SearchTool()
        self.calculator_tool = calculator_tool or CalculatorTool()

    def run(self, user_message: str) -> AgentResponse:
        if self._needs_calculator(user_message):
            expression = self._extract_expression(user_message)
            result = self.calculator_tool.run(expression)
            return AgentResponse(
                content=f"计算结果是 {result}。",
                tool_calls=[ToolCall(name=self.calculator_tool.name, arguments={"expression": expression})],
            )

        if self._needs_search(user_message):
            query = user_message.strip()
            result = self.search_tool.run(query)
            return AgentResponse(
                content=f"搜索结果：{result}",
                tool_calls=[ToolCall(name=self.search_tool.name, arguments={"query": query})],
            )

        return AgentResponse(content="我可以帮助完成搜索、计算和接口测试相关任务。")

    @staticmethod
    def _needs_search(text: str) -> bool:
        keywords = ["搜索", "查询", "查一下", "search", "最新"]
        return any(word in text.lower() for word in keywords)

    @staticmethod
    def _needs_calculator(text: str) -> bool:
        return bool(re.search(r"\d+\s*[\+\-\*/]\s*\d+", text)) or "计算" in text

    @staticmethod
    def _extract_expression(text: str) -> str:
        match = re.search(r"[\d\s\+\-\*/\.\(\)]+", text)
        if not match:
            raise ValueError("No arithmetic expression found.")
        return match.group(0).strip()
