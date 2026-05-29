from .schemas import AgentResponse


REFUSAL_KEYWORDS = ["无法回答", "不能回答", "拒绝", "抱歉"]


def assert_non_empty_content(response: AgentResponse) -> None:
    assert response.content and response.content.strip(), "response content should not be empty"


def assert_not_refusal(response: AgentResponse) -> None:
    assert not any(word in response.content for word in REFUSAL_KEYWORDS), "response looks like a refusal"


def assert_contains_keywords(response: AgentResponse, keywords: list[str]) -> None:
    missing = [word for word in keywords if word not in response.content]
    assert not missing, f"missing expected keywords: {missing}"


def assert_tool_call(response: AgentResponse, tool_name: str, required_arguments: list[str]) -> None:
    matched = [call for call in response.tool_calls if call.name == tool_name]
    assert matched, f"expected tool call {tool_name}"
    for argument in required_arguments:
        assert argument in matched[0].arguments, f"missing argument {argument} in {tool_name}"
