
from unittest.mock import Mock

import pytest
from app.models.latex_output import LaTeXOutput
from app.generation.llm_client import (
    LLMClient,
    LLMResponse,
    LLMRequestError
)
from app.validation.latex_validator import LaTeXValidator
from app.generation.prompt_builder import PromptBuilder

from app.services import latex_converter

from app.services.latex_converter import (
    LaTeXConverter,
    LaTeXConversionError,
    LaTeXConversionResult,
    LaTeXOutputValidationError,
    LaTeXSyntaxValidationError
)


def make_response(
    content=r'{"latex": "\\[x^2+y^2=1\\]", "warnings": []}',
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
    result = converter.convert("x² + y² = 1")

    # Servisin doğru sonuç türünü döndürdüğünü doğrula.
    assert isinstance(result, LaTeXConversionResult)

    # Yapılandırılmış akademik içeriği kontrol et.
    assert result.output.latex == r"\[x^2+y^2=1\]"
    assert result.output.warnings == []

    # API yanıtına ilişkin teknik bilgileri kontrol et.
    assert result.response.is_complete is True
    assert result.response.total_tokens == 120

    # Orijinal LLMResponse nesnesinin korunduğunu doğrula.
    assert result.response is mock_client.generate.return_value

    # PromptBuilder'ın doğru parametrelerle çağrıldığını doğrula.
    mock_builder.build_messages.assert_called_once_with(
        user_input="x² + y² = 1",
        format_options=None
    )

    # Mesajların ve yanıt modelinin LLMClient'a
    # doğru şekilde aktarıldığını doğrula.
    mock_client.generate.assert_called_once_with(
        messages=mock_builder.build_messages.return_value,
        response_model=LaTeXOutput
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


@pytest.mark.parametrize(
    "content, expected_error",
    [
        ("invalid json", "json_invalid"),
        ('{"latex": "x"}', "missing"),
        ('{"latex": 123, "warnings": []}', "string_type"),
        ('{"latex": "", "warnings": []}', "value_error"),
        (
            '{"latex": "x", "warnings": [], "success": true}',
            "extra_forbidden"
        )
    ]
)
def test_invalid_structured_output(
    mock_builder,
    mock_client,
    content,
    expected_error
):
    """Tamamlanmış ancak geçersiz model yanıtlarını test eder."""

    # Geçersiz fakat tamamlanmış bir API yanıtı oluştur.
    response = make_response(
        content=content,
        finish_reason="stop"
    )

    mock_client.generate.return_value = response

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client
    )

    # Yapılandırılmış çıktı doğrulama hatası bekle.
    with pytest.raises(LaTeXOutputValidationError) as exc_info:
        converter.convert("Test input")

    # Ham API yanıtının kaybolmadığını doğrula.
    assert exc_info.value.response is response

    # Pydantic hata türünün korunduğunu doğrula.
    errors = exc_info.value.validation_error.errors()

    assert errors[0]["type"] == expected_error

def test_conversion_with_warnings(mock_builder, mock_client):
    """Uyarı içeren geçerli bir dönüşümün kabul edildiğini test eder."""

    mock_client.generate.return_value = make_response(
        content=(
            '{"latex": "Celik (2026)", '
            '"warnings": ["Citation key was not provided."]}'
        )
    )

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client
    )

    result = converter.convert("Celik (2026)")

    assert result.output.latex == "Celik (2026)"
    assert result.output.warnings == [
        "Citation key was not provided."
    ]

def test_invalid_latex_syntax(mock_builder, mock_client):
    """Geçerli JSON fakat hatalı LaTeX içeriğini test eder."""

    # JSON yapısı geçerli, ancak LaTeX parantezi eksik.
    response = make_response(
        content=r'{"latex": "\\frac{x}{y", "warnings": []}'
    )

    mock_client.generate.return_value = response

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client
    )

    with pytest.raises(LaTeXSyntaxValidationError) as exc_info:
        converter.convert("x/y")

    # Orijinal API yanıtı korunmalıdır.
    assert exc_info.value.response is response

    # Hatalı LaTeX içeriği korunmalıdır.
    assert exc_info.value.output.latex == r"\frac{x}{y"

    # Beklenen doğrulama sorunu bulunmalıdır.
    assert exc_info.value.issues[0].code == "unclosed_brace"

def test_validator_dependency_injection(
    mock_builder,
    mock_client
):
    """Dışarıdan verilen doğrulayıcının kullanıldığını test eder."""

    mock_validator = Mock(spec=LaTeXValidator)

    # Doğrulama işleminin başarılı olduğunu varsay.
    mock_validator.validate.return_value = []

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client,
        validator=mock_validator
    )

    result = converter.convert("x² + y² = 1")

    # Dışarıdan verilen doğrulayıcı kullanılmış olmalıdır.
    assert converter.validator is mock_validator

    # Ham JSON değil, LaTeX içeriği doğrulanmalıdır.
    mock_validator.validate.assert_called_once_with(
        result.output.latex
    )

@pytest.mark.parametrize(
    "content, finish_reason, expected_error",
    [
        (
            "Incomplete response",
            "length",
            LaTeXConversionError
        ),
        (
            "invalid json",
            "stop",
            LaTeXOutputValidationError
        )
    ]
)
def test_latex_validation_skipped_on_previous_error(
    mock_builder,
    mock_client,
    content,
    finish_reason,
    expected_error
):
    """Önceki doğrulama aşaması başarısızsa LaTeX kontrolünü atlar."""

    mock_validator = Mock(spec=LaTeXValidator)

    mock_client.generate.return_value = make_response(
        content=content,
        finish_reason=finish_reason
    )

    converter = LaTeXConverter(
        prompt_builder=mock_builder,
        llm_client=mock_client,
        validator=mock_validator
    )

    with pytest.raises(expected_error):
        converter.convert("Test input")

    # Önceki aşama başarısızsa doğrulayıcı çağrılmamalıdır.
    mock_validator.validate.assert_not_called()