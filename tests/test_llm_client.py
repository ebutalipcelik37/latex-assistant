from types import SimpleNamespace
from unittest.mock import Mock

import pytest
import groq
import yaml

from app.generation import llm_client


@pytest.fixture
def config_file(tmp_path):
    """Testlere özel geçici YAML dosyası oluşturur."""

    config = {
        "llm": {
            "model": "openai/gpt-oss-120b",
            "temperature": 0.6,
            "reasoning_effort": "medium",
            "max_completion_tokens": 2048,
            "timeout_seconds": 30.0
        }
    }

    path = tmp_path / "app.yaml"
    path.write_text(
        yaml.safe_dump(config),
        encoding="utf-8"
    )

    return path


@pytest.fixture
def fake_groq(monkeypatch):
    """Gerçek Groq istemcisinin yerine test nesnesi oluşturur."""

    # Gerçek API anahtarının okunmasını engelle.
    monkeypatch.setattr(
        llm_client, "load_dotenv", Mock()
    )

    monkeypatch.setenv("GROQ_API_KEY", "test-key")

    # Gerçek Groq istemcisini taklit et.
    fake_client = Mock()

    monkeypatch.setattr(
        llm_client,
        "Groq",
        Mock(return_value=fake_client)
    )

    return fake_client


def make_response(content="Test successful.", finish_reason="stop"):
    """Groq API yanıtına benzeyen örnek bir nesne oluşturur."""

    return SimpleNamespace(
        model="openai/gpt-oss-120b",
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=content),
                finish_reason=finish_reason
            )
        ],
        usage=SimpleNamespace(
            prompt_tokens=20,
            completion_tokens=10,
            total_tokens=30
        )
    )


def test_successful_response(config_file, fake_groq):
    """Normal bir API yanıtının doğru işlendiğini test eder."""

    fake_groq.chat.completions.create.return_value = make_response()

    client = llm_client.LLMClient(config_path=config_file)

    response = client.generate(
        user_prompt="Test",
        system_prompt="You are an assistant."
    )

    assert response.content == "Test successful."
    assert response.model == "openai/gpt-oss-120b"
    assert response.input_tokens == 20
    assert response.output_tokens == 10
    assert response.total_tokens == 30
    assert response.is_complete is True

    # API isteğinin doğru mesajlarla hazırlandığını kontrol et.
    request = fake_groq.chat.completions.create.call_args.kwargs

    assert request["messages"] == [
        {"role": "system", "content": "You are an assistant."},
        {"role": "user", "content": "Test"}
    ]


def test_missing_config(tmp_path, fake_groq):
    """YAML dosyası bulunmadığında hata bekler."""

    with pytest.raises(llm_client.LLMConfigurationError):
        llm_client.LLMClient(
            config_path=tmp_path / "missing.yaml"
        )


def test_invalid_yaml(config_file, fake_groq):
    """Bozuk YAML sözdizimini test eder."""

    config_file.write_text("llm: [", encoding="utf-8")

    with pytest.raises(llm_client.LLMConfigurationError):
        llm_client.LLMClient(config_path=config_file)


def test_invalid_temperature(config_file, fake_groq):
    """Geçersiz temperature parametresini test eder."""

    config = yaml.safe_load(
        config_file.read_text(encoding="utf-8")
    )

    config["llm"]["temperature"] = 2.5

    config_file.write_text(
        yaml.safe_dump(config),
        encoding="utf-8"
    )

    with pytest.raises(llm_client.LLMConfigurationError):
        llm_client.LLMClient(config_path=config_file)


def test_missing_api_key(
    config_file, fake_groq, monkeypatch
):
    """API anahtarı bulunmadığında hata bekler."""

    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with pytest.raises(llm_client.LLMConfigurationError):
        llm_client.LLMClient(config_path=config_file)


@pytest.mark.parametrize(
    "content, finish_reason",
    [
        ("Incomplete response", "length"),
        ("", "stop")
    ]
)
def test_incomplete_response(
    config_file, fake_groq, content, finish_reason
):
    """Eksik ve boş API yanıtlarını test eder."""

    fake_groq.chat.completions.create.return_value = (
        make_response(content, finish_reason)
    )

    client = llm_client.LLMClient(config_path=config_file)

    response = client.generate("Test")

    assert response.is_complete is False


@pytest.mark.parametrize(
    "error, expected_message",
    [
        (
            groq.APITimeoutError(request=Mock()),
            "yanıt süresi aşıldı"
        ),
        (
            groq.APIConnectionError(request=Mock()),
            "bağlantısı kurulamadı"
        ),
        (
            groq.RateLimitError(
                "Rate limit",
                response=Mock(status_code=429),
                body=None
            ),
            "kullanım limitine ulaşıldı"
        ),
        (
            groq.AuthenticationError(
                "Authentication failed",
                response=Mock(status_code=401),
                body=None
            ),
            "kimlik doğrulaması başarısız"
        )
    ]
)
def test_api_errors(
    config_file, fake_groq, error, expected_message
):
    """Farklı API hata türlerinin yönetilmesini test eder."""

    fake_groq.chat.completions.create.side_effect = error

    client = llm_client.LLMClient(config_path=config_file)

    with pytest.raises(
        llm_client.LLMRequestError,
        match=expected_message
    ):
        client.generate("Test")
