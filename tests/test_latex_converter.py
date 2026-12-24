
from unittest.mock import Mock

import pytest

from app.generation.llm_client import (
    LLMClient,
    LLMResponse,
    LLMRequestError
)

from app.generation.prompt_builder import PromptBuilder

from app.services import latex_converter

from app.services.latex_converter import (
    LaTeXConverter,
    LaTeXConversionError
)


def make_response(
    content=r"\[x^2+y^2=1\]",
    finish_reason="stop"
):
    """Testlerde kullanılacak örnek model yanıtını oluşturur."""

    return LLMResponse(
        content=content,
        model="openai/gpt-oss-120b",
        input_tokens=100,
        output_tokens=20,
        total_tokens=120,
        elapsed_time=0.5,
        finish_reason=finish_reason
    )


@pytest.fixture
def mock_builder():
    """Gerçek PromptBuilder yerine kullanılacak Mock nesnesi."""

    builder = Mock(spec=PromptBuilder)

    # Örnek mesaj listesini hazırla.
    builder.build_messages.return_value = [
        {
            "role": "system",
            "content": "You are a LaTeX converter."
        },
        {
            "role": "user",
            "content": "x² + y² = 1"
        }
    ]

    return builder


@pytest.fixture
def mock_client():
    """Gerçek LLMClient yerine kullanılacak Mock nesnesi."""

    client = Mock(spec=LLMClient)

    # Gerçek API çağrısı yerine örnek yanıt döndür.
    client.generate.return_value = make_response()

    return client


def test_successful_conversion(mock_builder, mock_client):
    """Başarılı LaTeX dönüşümünü test eder."""

    # Bağımlılıkları dışarıdan servise aktar.
    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client
    )

    # Dönüşüm işlemini gerçekleştir.
    response = converter.convert("x² + y² = 1")

    # Model yanıtının doğru döndürüldüğünü kontrol et.
    assert response.content == r"\[x^2+y^2=1\]"
    assert response.is_complete is True
    assert response.total_tokens == 120

    # Orijinal LLMResponse nesnesinin korunduğunu doğrula.
    assert response is mock_client.generate.return_value

    # PromptBuilder'ın doğru parametrelerle çağrıldığını doğrula.
    mock_builder.build_messages.assert_called_once_with(
        user_input="x² + y² = 1",
        format_options=None
    )

    # Oluşturulan mesajların LLMClient'a aktarıldığını doğrula.
    mock_client.generate.assert_called_once_with(
        messages=mock_builder.build_messages.return_value
    )


def test_default_dependencies(
    monkeypatch,
    mock_builder,
    mock_client
):
    """Bağımlılık verilmediğinde varsayılan nesnelerin oluşturulmasını test eder."""

    # Gerçek sınıf oluşturucularının yerine Mock nesneleri kullan.
    builder_constructor = Mock(return_value=mock_builder)
    client_constructor = Mock(return_value=mock_client)

    monkeypatch.setattr(
        latex_converter,
        "PromptBuilder",
        builder_constructor
    )

    monkeypatch.setattr(
        latex_converter,
        "LLMClient",
        client_constructor
    )

    # Bağımlılıkları dışarıdan vermeden servisi oluştur.
    converter = LaTeXConverter()

    # Varsayılan nesnelerin oluşturulduğunu doğrula.
    builder_constructor.assert_called_once_with()
    client_constructor.assert_called_once_with()

    # Oluşturulan nesnelerin servise atandığını doğrula.
    assert converter.prompt_builder is mock_builder
    assert converter.llm_client is mock_client


def test_real_prompt_builder_integration(mock_client):
    """Gerçek PromptBuilder ile servis entegrasyonunu test eder."""

    # Gerçek PromptBuilder nesnesini oluştur.
    builder = PromptBuilder()

    # Yalnızca LLMClient yerine Mock kullan.
    converter = LaTeXConverter(
        prompt_builder=builder,
        llm_client=mock_client
    )

    user_input = "x² + y² = 1"
    format_options = "Numaralandırılmış denklem üret."

    # Gerçek mesaj hazırlama zincirini çalıştır.
    converter.convert(
        user_input=user_input,
        format_options=format_options
    )

    # LLMClient'a gönderilen mesajları al.
    messages = mock_client.generate.call_args.kwargs["messages"]

    # Beş few-shot örneğiyle 12 mesaj oluşturulmalıdır.
    assert len(messages) == 12

    # Mesajların başlangıç ve bitiş rollerini kontrol et.
    assert messages[0]["role"] == "system"
    assert messages[-1]["role"] == "user"

    # Gerçek kullanıcı girdisinin son mesaja eklendiğini doğrula.
    assert user_input in messages[-1]["content"]

    # Biçim tercihinin doğru aktarıldığını doğrula.
    assert format_options in messages[-1]["content"]

    # LLMClient'ın yalnızca bir kez çağrıldığını doğrula.
    mock_client.generate.assert_called_once()


@pytest.mark.parametrize(
    "user_input",
    ["", "   ", None]
)
def test_invalid_user_input(mock_client, user_input):
    """Geçersiz kullanıcı girdilerinin LLMClient'a ulaşmadığını test eder."""

    converter = LaTeXConverter(
        prompt_builder=PromptBuilder(),
        llm_client=mock_client
    )

    # PromptBuilder'ın geçersiz girdiyi reddetmesini bekle.
    with pytest.raises(ValueError):
        converter.convert(user_input)

    # Hatalı girdi için model isteği oluşturulmamalıdır.
    mock_client.generate.assert_not_called()


@pytest.mark.parametrize(
    "content, finish_reason",
    [
        (r"\frac{a", "length"),
        ("", "stop"),
        (None, "stop")
    ]
)
def test_incomplete_conversion(
    mock_builder,
    mock_client,
    content,
    finish_reason
):
    """Tamamlanamayan model yanıtlarının reddedildiğini test eder."""

    # Tamamlanmamış bir model yanıtı oluştur.
    response = make_response(
        content=content,
        finish_reason=finish_reason
    )

    mock_client.generate.return_value = response

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client
    )

    # Dönüşüm hatası oluşmasını bekle.
    with pytest.raises(
        LaTeXConversionError,
        match="LaTeX dönüşümü tamamlanamadı"
    ) as exc_info:
        converter.convert("Test input")

    # Hata oluştuğunda orijinal yanıtın korunduğunu doğrula.
    assert exc_info.value.response is response


def test_api_error_propagation(mock_builder, mock_client):
    """API hatalarının servis tarafından gizlenmediğini test eder."""

    # API iletişiminde hata meydana geldiğini taklit et.
    error = LLMRequestError("Groq API bağlantısı kurulamadı.")

    mock_client.generate.side_effect = error

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client
    )

    # API hatasının değiştirilmeden üst katmana iletilmesini bekle.
    with pytest.raises(LLMRequestError) as exc_info:
        converter.convert("Test input")

    assert exc_info.value is error
