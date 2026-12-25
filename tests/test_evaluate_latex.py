
import json
from unittest.mock import Mock

import pytest
from pydantic import ValidationError

from app.generation.llm_client import (
    LLMResponse,
    LLMRequestError
)
from app.validation.latex_validator import LaTeXValidator
from app.models.latex_output import LaTeXOutput

from app.services.latex_converter import (
    LaTeXConversionResult,
    LaTeXConversionError,
    LaTeXOutputValidationError,
    LaTeXSyntaxValidationError
)

from scripts import evaluate_latex


@pytest.fixture
def case():
    """Tek bir örnek değerlendirme senaryosu oluşturur."""

    return {
        "id": "T01",
        "category": "equation",
        "input": "E=mc²",
        "format_options": None,
        "expected": {
            "content": "İçerik korunmalıdır.",
            "latex": "LaTeX çıktısı doğru olmalıdır.",
            "instructions": "Denklem değiştirilmemelidir."
        }
    }


def make_response(
    content='{"latex": "E=mc^2", "warnings": []}',
    finish_reason="stop"
):
    """Testlere özel örnek API yanıtı oluşturur."""

    return LLMResponse(
        content=content,
        model="openai/gpt-oss-120b",
        input_tokens=20,
        output_tokens=10,
        total_tokens=30,
        elapsed_time=0.5,
        finish_reason=finish_reason
    )


def test_successful_evaluation(case):
    """Başarılı yapılandırılmış çıktının kaydedilmesini test eder."""

    response = make_response()

    output = LaTeXOutput.model_validate_json(response.content)

    converter = Mock()

    converter.convert.return_value = LaTeXConversionResult(
        output=output,
        response=response
    )

    result = evaluate_latex.evaluate_case(converter, case)

    assert result["status"] == "completed"
    assert result["output"]["latex"] == "E=mc^2"
    assert result["output"]["warnings"] == []
    assert result["response"]["total_tokens"] == 30
    assert result["response"]["is_complete"] is True
    assert result["validation_errors"] == []

    # Sonucun JSON biçiminde kaydedilebilir olduğunu doğrula.
    json.dumps(result)

    converter.convert.assert_called_once_with(
        user_input=case["input"],
        format_options=None
    )


def test_incomplete_evaluation(case):
    """Tamamlanmamış API yanıtının kaydedilmesini test eder."""

    converter = Mock()

    response = make_response(
        content="Incomplete response",
        finish_reason="length"
    )

    converter.convert.side_effect = LaTeXConversionError(response)

    result = evaluate_latex.evaluate_case(converter, case)

    assert result["status"] == "incomplete"
    assert result["output"] is None
    assert result["response"]["is_complete"] is False
    assert result["error"] is not None


def test_validation_error_evaluation(case):
    """Yapılandırılmış çıktı hatalarının kaydedilmesini test eder."""

    response = make_response(content="invalid json")

    # Gerçek bir Pydantic doğrulama hatası oluştur.
    with pytest.raises(ValidationError) as exc_info:
        LaTeXOutput.model_validate_json(response.content)

    converter = Mock()

    converter.convert.side_effect = LaTeXOutputValidationError(
        response=response,
        validation_error=exc_info.value
    )

    result = evaluate_latex.evaluate_case(converter, case)

    assert result["status"] == "validation_error"
    assert result["validation_stage"] == "schema"
    assert result["output"] is None
    assert result["response"]["is_complete"] is True

    assert result["validation_errors"][0]["type"] == "json_invalid"

    # Hata ayrıntılarının JSON kaydına yazılabildiğini doğrula.
    json.dumps(result)


def test_api_error_evaluation(case):
    """API hatalarının kayıt altına alınmasını test eder."""

    converter = Mock()

    converter.convert.side_effect = LLMRequestError("API error")

    result = evaluate_latex.evaluate_case(converter, case)

    assert result["status"] == "api_error"
    assert result["response"] is None
    assert result["output"] is None


def test_update_summary():
    """Değerlendirme durumlarının doğru sayıldığını test eder."""

    report = {
        "planned_cases": 6,
        "results": [
            {"status": "completed"},
            {"status": "incomplete"},
            {
                "status": "validation_error",
                "validation_stage": "schema"
            },
            {
                "status": "validation_error",
                "validation_stage": "latex"
            },
            {"status": "api_error"}
        ]
    }

    evaluate_latex.update_summary(report)

    assert report["summary"] == {
        "planned": 6,
        "attempted": 5,
        "completed": 1,
        "incomplete": 1,
        "validation_errors": 2,
        "schema_validation_errors": 1,
        "latex_validation_errors": 1,
        "api_errors": 1,
        "not_run": 1
    }

def test_latex_syntax_error_evaluation(case):
    """LaTeX yapısal doğrulama hatalarının kaydedilmesini test eder."""

    # JSON yapısı geçerli fakat LaTeX içeriği hatalı.
    response = make_response(
        content=r'{"latex": "\\frac{x}{y", "warnings": []}'
    )

    output = LaTeXOutput.model_validate_json(
        response.content
    )

    # Gerçek doğrulayıcıyla LaTeX sorunlarını tespit et.
    issues = LaTeXValidator().validate(output.latex)

    assert issues

    converter = Mock()

    converter.convert.side_effect = LaTeXSyntaxValidationError(
        response=response,
        output=output,
        issues=issues
    )

    result = evaluate_latex.evaluate_case(converter, case)

    assert result["status"] == "validation_error"
    assert result["validation_stage"] == "latex"

    # Ham API yanıtı ve hatalı LaTeX çıktısı korunmalıdır.
    assert result["response"]["is_complete"] is True
    assert result["output"]["latex"] == r"\frac{x}{y"

    # Tespit edilen yapısal sorun kaydedilmelidir.
    assert (
        result["validation_errors"][0]["type"]
        == "unclosed_brace"
    )

    # Sonuç JSON biçiminde kaydedilebilir olmalıdır.
    json.dumps(result)