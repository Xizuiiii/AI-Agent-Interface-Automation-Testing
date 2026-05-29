import pytest

from agent_testing.assertions import (
    assert_contains_keywords,
    assert_non_empty_content,
    assert_not_refusal,
    assert_tool_call,
)
from agent_testing.schemas import AgentResponse, ToolCall


def test_response_quality_assertions_pass_for_valid_response():
    response = AgentResponse(
        content="搜索结果：DeepSeek 提供 Chat Completion API。",
        tool_calls=[ToolCall(name="web_search", arguments={"query": "DeepSeek API"})],
    )

    assert_non_empty_content(response)
    assert_not_refusal(response)
    assert_contains_keywords(response, ["DeepSeek", "API"])
    assert_tool_call(response, "web_search", ["query"])


def test_empty_response_is_detected():
    with pytest.raises(AssertionError):
        assert_non_empty_content(AgentResponse(content=""))


def test_refusal_response_is_detected():
    with pytest.raises(AssertionError):
        assert_not_refusal(AgentResponse(content="抱歉，无法回答这个问题。"))


def test_missing_keyword_is_detected():
    with pytest.raises(AssertionError):
        assert_contains_keywords(AgentResponse(content="计算结果是 42。"), ["DeepSeek"])
