import pytest

from agent_testing.client import DeepSeekClient


def test_client_rejects_empty_messages_before_request():
    client = DeepSeekClient()

    with pytest.raises(ValueError, match="messages cannot be empty"):
        client.chat_completion([])


def test_client_rejects_invalid_temperature_before_request():
    client = DeepSeekClient()

    with pytest.raises(ValueError, match="temperature"):
        client.chat_completion([{"role": "user", "content": "hello"}], temperature=3)


def test_client_rejects_invalid_max_tokens_before_request():
    client = DeepSeekClient()

    with pytest.raises(ValueError, match="max_tokens"):
        client.chat_completion([{"role": "user", "content": "hello"}], max_tokens=0)


@pytest.mark.live
def test_live_deepseek_chat_completion_smoke():
    client = DeepSeekClient()

    result = client.chat_completion(
        [{"role": "user", "content": "用一句话说明 Pytest 是什么。"}],
        temperature=0.2,
        max_tokens=128,
    )

    assert "choices" in result
    assert result["choices"][0]["message"]["content"].strip()
