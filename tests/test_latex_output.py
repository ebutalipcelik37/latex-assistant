
import pytest
from pydantic import ValidationError

from app.models.latex_output import LaTeXOutput


def test_valid_output():
    """Geçerli LaTeX içeriğinin korunduğunu test eder."""

    latex = "\nE=mc^2\n"

    result = LaTeXOutput(
        latex=latex,
        warnings=["Örnek uyarı"]
    )

    assert result.latex == latex
    assert result.warnings == ["Örnek uyarı"]


def test_empty_warnings():
    """Boş uyarı listesinin geçerli olduğunu test eder."""

    result = LaTeXOutput(
        latex="E=mc^2",
        warnings=[]
    )

    assert result.warnings == []


# Farklı geçersiz girdileri aynı test fonksiyonuyla kontrol et.
@pytest.mark.parametrize(
    "data, expected_field, expected_error",
    [
        (
            {"latex": 123, "warnings": []},
            "latex",
            "string_type"
        ),
        (
            {"latex": "x", "warnings": "Uyarı"},
            "warnings",
            "list_type"
        ),
        (
            {"latex": "x", "warnings": [123]},
            "warnings",
            "string_type"
        ),
        (
            {"warnings": []},
            "latex",
            "missing"
        ),
        (
            {"latex": "x"},
            "warnings",
            "missing"
        ),
        (
            {"latex": "x", "warnings": [], "success": True},
            "success",
            "extra_forbidden"
        ),
        (
            {"latex": "", "warnings": []},
            "latex",
            "value_error"
        ),
        (
            {"latex": " \n\t", "warnings": []},
            "latex",
            "value_error"
        ),
    ]
)
def test_invalid_output(data, expected_field, expected_error):
    """Geçersiz yapılandırılmış yanıtların reddedildiğini test eder."""

    with pytest.raises(ValidationError) as exc_info:
        LaTeXOutput.model_validate(data)

    # Oluşan doğrulama hatasının ayrıntılarını al.
    error = exc_info.value.errors()[0]

    # Hatanın doğru alanda ve doğru türde oluştuğunu doğrula.
    assert error["loc"][0] == expected_field
    assert error["type"] == expected_error


def test_validate_json():
    """Ham JSON yanıtının doğru ayrıştırıldığını test eder."""

    raw_json = r'{"latex": "\\frac{x}{y}", "warnings": []}'

    result = LaTeXOutput.model_validate_json(raw_json)

    assert result.latex == r"\frac{x}{y}"
    assert result.warnings == []


def test_invalid_json():
    """Bozuk JSON metninin reddedildiğini test eder."""

    with pytest.raises(ValidationError) as exc_info:
        LaTeXOutput.model_validate_json("invalid json")

    assert exc_info.value.errors()[0]["type"] == "json_invalid"


def test_json_schema():
    """Otomatik üretilen JSON Schema'nın temel kurallarını test eder."""

    schema = LaTeXOutput.model_json_schema()

    assert schema["type"] == "object"
    assert schema["additionalProperties"] is False

    assert set(schema["required"]) == {
        "latex",
        "warnings"
    }

    assert schema["properties"]["latex"]["type"] == "string"

    assert schema["properties"]["warnings"]["type"] == "array"

    assert (
        schema["properties"]["warnings"]["items"]["type"]
        == "string"
    )
