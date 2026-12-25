from pyexpat.errors import messages
from types import SimpleNamespace
from unittest.mock import Mock
from xmlrpc import client

from httpx import request
import pytest
import groq
import yaml
from app.models.latex_output import LaTeXOutput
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

    messages = [
    {"role": "system", "content": "You are an assistant."},
    {"role": "user", "content": "Example question"},
    {"role": "assistant", "content": "Example answer"},
    {"role": "user", "content": "Test"}
    ]

    response = client.generate(messages)

    assert response.content == "Test successful."
    assert response.model == "openai/gpt-oss-120b"
    assert response.input_tokens == 20
    assert response.output_tokens == 10
    assert response.total_tokens == 30
    assert response.is_complete is True

    # API isteğinin doğru mesajlarla hazırlandığını kontrol et.
    request = fake_groq.chat.completions.create.call_args.kwargs
    # Normal isteklerde Structured Output kullanılmamalıdır.
    assert "response_format" not in request
    assert request["messages"] == [
    {"role": "system", "content": "You are an assistant."},
    {"role": "user", "content": "Example question"},
    {"role": "assistant", "content": "Example answer"},
    {"role": "user", "content": "Test"}
    ]
    fake_groq.chat.completions.create.assert_called_once()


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

    response = client.generate([
    {"role": "user", "content": "Test"}
    ])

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
        client.generate([
        {"role": "user", "content": "Test"}
        ])


@pytest.mark.parametrize(
    "messages, expected_message",
    [
        # Geçersiz mesaj listesi
        (None, "Mesaj listesi boş veya geçersiz"),

        # Boş mesaj listesi
        ([], "Mesaj listesi boş veya geçersiz"),

        # Liste yerine metin gönderilmesi
        ("Test", "Mesaj listesi boş veya geçersiz"),

        # Sözlük yerine metin içeren mesaj
        (["Test"], "mesaj geçersiz"),

        # Eksik mesaj alanı
        (
            [{"role": "user"}],
            "mesajın alanları geçersiz"
        ),

        # Desteklenmeyen ek mesaj alanı
        (
            [{
                "role": "user",
                "content": "Test",
                "name": "example"
            }],
            "mesajın alanları geçersiz"
        ),

        # Desteklenmeyen mesaj rolü
        (
            [{"role": "admin", "content": "Test"}],
            "mesajın rolü geçersiz"
        ),

        # Boşluklardan oluşan mesaj içeriği
        (
            [{"role": "user", "content": "   "}],
            "mesajın içeriği boş veya geçersiz"
        ),

        # Metin yerine sayısal mesaj içeriği
        (
            [{"role": "user", "content": 123}],
            "mesajın içeriği boş veya geçersiz"
        )
    ]
)
def test_invalid_messages(
    config_file,
    fake_groq,
    messages,
    expected_message
):
    """Geçersiz mesajların API isteğinden önce reddedildiğini test eder."""

    # Test ortamındaki LLMClient nesnesini oluştur.
    client = llm_client.LLMClient(
        config_path=config_file
    )

    # Geçersiz mesaj nedeniyle ValueError bekle.
    with pytest.raises(
        ValueError,
        match=expected_message
    ):
        client.generate(messages)

    # Hatalı mesajların API'ye gönderilmediğini doğrula.
    fake_groq.chat.completions.create.assert_not_called()

def test_structured_output_request(config_file, fake_groq):
    """Structured Output parametrelerinin doğru gönderildiğini test eder."""

    raw_json = '{"latex": "E=mc^2", "warnings": []}'

    fake_groq.chat.completions.create.return_value = (
        make_response(content=raw_json)
    )

    client = llm_client.LLMClient(config_path=config_file)

    response = client.generate(
        messages=[{"role": "user", "content": "Convert"}],
        response_model=LaTeXOutput
    )

    # Modele gönderilen API parametrelerini al.
    request = fake_groq.chat.completions.create.call_args.kwargs

    response_format = request["response_format"]

    assert response_format["type"] == "json_schema"

    schema_config = response_format["json_schema"]

    assert schema_config["name"] == "LaTeXOutput"
    assert schema_config["strict"] is True
    assert schema_config["schema"] == LaTeXOutput.model_json_schema()

    # Ham JSON yanıtı ve teknik bilgiler korunmalıdır.
    assert response.content == raw_json
    assert response.is_complete is True
    assert response.total_tokens == 30


def test_invalid_response_model(config_file, fake_groq):
    """Geçersiz yanıt modelinin API isteğinden önce reddedildiğini test eder."""

    client = llm_client.LLMClient(config_path=config_file)

    with pytest.raises(ValueError, match="response_model"):
        client.generate(
            messages=[{"role": "user", "content": "Test"}],
            response_model=str
        )

    # Geçersiz model için API isteği oluşturulmamalıdır.
    fake_groq.chat.completions.create.assert_not_called()
