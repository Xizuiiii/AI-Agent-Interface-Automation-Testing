from agent_testing.agent import TaskAgent
from agent_testing.assertions import assert_contains_keywords, assert_non_empty_content, assert_tool_call


def test_agent_triggers_search_tool_for_search_task():
    agent = TaskAgent()

    response = agent.run("帮我搜索 DeepSeek API 是什么")

    assert_non_empty_content(response)
    assert_tool_call(response, "web_search", ["query"])
    assert_contains_keywords(response, ["搜索结果", "DeepSeek"])


def test_agent_triggers_calculator_tool_for_math_task():
    agent = TaskAgent()

    response = agent.run("请计算 18 * 7")

    assert_non_empty_content(response)
    assert_tool_call(response, "calculator", ["expression"])
    assert_contains_keywords(response, ["126"])


def test_agent_returns_plain_answer_without_tool_when_not_needed():
    agent = TaskAgent()

    response = agent.run("你可以做什么")

    assert_non_empty_content(response)
    assert response.tool_calls == []
