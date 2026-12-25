
import pytest
import yaml
from app.models.latex_output import LaTeXOutput
from app.generation.prompt_builder import (
    PromptBuilder,
    PromptConfigurationError
)


@pytest.fixture
def prompt_config(tmp_path):
    """Testlere özel geçerli bir prompt yapılandırması oluşturur."""

    # Gerçek yapılandırmadan bağımsız test verileri.
    config = {
        "latex_converter": {
            "system_prompt": "You are a LaTeX converter.",

            "user_prompt_template": (
                "Format: {format_options}\n"
                "Content: {user_input}"
            ),

            "default_format_options": "Unnumbered equation",

            "few_shot_examples": [
                {
                    "input": "x²",
                    "output": {
                        "latex": r"\(x^2\)",
                        "warnings": []
                    }
                },
                {
                    "input": "a/b",
                    "output": {
                        "latex": r"\(\frac{a}{b}\)",
                        "warnings": []
                    }
                }
]
        }
    }

    # Test için geçici bir YAML dosyası oluştur.
    path = tmp_path / "prompts.yaml"

    path.write_text(
        yaml.safe_dump(config, allow_unicode=True),
        encoding="utf-8"
    )

    return path


def test_default_user_prompt(prompt_config):
    """Varsayılan biçim tercihiyle User Prompt oluşturmayı test eder."""

    builder = PromptBuilder(config_path=prompt_config)

    result = builder.build_user_prompt("x² + y² = 1")

    assert result == (
        "Format: Unnumbered equation\n"
        "Content: x² + y² = 1"
    )


def test_custom_format_options(prompt_config):
    """Kullanıcıya özel biçim tercihlerini test eder."""

    builder = PromptBuilder(config_path=prompt_config)

    result = builder.build_user_prompt(
        user_input="x² + y² = 1",
        format_options="Numbered equation"
    )

    assert "Format: Numbered equation" in result
    assert "x² + y² = 1" in result


def test_latex_commands_preserved(prompt_config):
    """Mevcut LaTeX komutlarının bozulmadığını test eder."""

    builder = PromptBuilder(config_path=prompt_config)

    # Raw string kullanarak LaTeX komutlarını koru.
    user_input = r"\frac{\partial u}{\partial t}"

    result = builder.build_user_prompt(user_input)

    assert user_input in result


def test_message_structure(prompt_config):
    """System, few-shot ve kullanıcı mesajlarının sırasını doğrular."""

    builder = PromptBuilder(config_path=prompt_config)

    messages = builder.build_messages(
        user_input="x² + y² = 1",
        format_options="Numbered equation"
    )

    # İki few-shot örneği ile toplam 6 mesaj beklenir.
    assert len(messages) == 6

    # Mesaj rollerinin sırasını kontrol et.
    assert [message["role"] for message in messages] == [
        "system",
        "user",
        "assistant",
        "user",
        "assistant",
        "user"
    ]

    # System Prompt içeriğini doğrula.
    assert messages[0]["content"] == "You are a LaTeX converter."

    # İlk örnek çiftinin içeriğini doğrula.
    assert messages[1]["content"] == (
        "Format: Unnumbered equation\n"
        "Content: x²"
    )

    first_output = LaTeXOutput.model_validate_json(
    messages[2]["content"]
)

    assert first_output.latex == r"\(x^2\)"
    assert first_output.warnings == []

    # İkinci örnek çiftinin içeriğini doğrula.
    assert messages[3]["content"] == (
        "Format: Unnumbered equation\n"
        "Content: a/b"
    )

    second_output = LaTeXOutput.model_validate_json(
        messages[4]["content"]
    )

    assert second_output.latex == r"\(\frac{a}{b}\)"
    assert second_output.warnings == []

    # Gerçek kullanıcı mesajının son sırada olduğunu doğrula.
    assert messages[-1]["content"] == (
        "Format: Numbered equation\n"
        "Content: x² + y² = 1"
    )


def test_real_prompt_configuration():
    """Projenin gerçek prompts.yaml dosyasını doğrular."""

    builder = PromptBuilder()

    messages = builder.build_messages("Test input")

    # Mevcut yapılandırmada 5 few-shot örneği bulunmalıdır.
    assert len(messages) == 12

    # YAML içindeki LaTeX komutlarının korunduğunu doğrula.
    # Beş assistant mesajının tamamını JSON olarak doğrula.
    outputs = [
        LaTeXOutput.model_validate_json(message["content"])
        for message in messages
        if message["role"] == "assistant"
    ]

    assert len(outputs) == 5

    # İkinci örnekteki LaTeX komutlarının korunduğunu doğrula.
    assert r"\frac{\partial u}{\partial t}" in outputs[1].latex

    # Beşinci örneğin uyarısının ayrı alanda tutulduğunu doğrula.
    assert outputs[4].warnings == [
        "Citation key was not provided."
    ]

    assert "% Citation key" not in outputs[4].latex

    assert messages[0]["role"] == "system"
    assert messages[-1]["role"] == "user"
    assert "Test input" in messages[-1]["content"]


def test_missing_prompt_file(tmp_path):
    """Prompt dosyası bulunamadığında hata bekler."""

    with pytest.raises(
        PromptConfigurationError,
        match="okunamadı"
    ):
        PromptBuilder(
            config_path=tmp_path / "missing.yaml"
        )


def test_invalid_yaml(prompt_config):
    """Hatalı YAML sözdizimini test eder."""

    # Geçici dosyanın içeriğini geçersiz YAML ile değiştir.
    prompt_config.write_text(
        "latex_converter: [",
        encoding="utf-8"
    )

    with pytest.raises(
        PromptConfigurationError,
        match="sözdizimi hatalı"
    ):
        PromptBuilder(config_path=prompt_config)


@pytest.mark.parametrize(
    "field",
    [
        "system_prompt",
        "user_prompt_template",
        "default_format_options"
    ]
)
def test_missing_required_field(prompt_config, field):
    """Zorunlu prompt alanlarının eksik olması durumunu test eder."""

    # Geçici YAML dosyasını oku.
    config = yaml.safe_load(
        prompt_config.read_text(encoding="utf-8")
    )

    # Test edilen zorunlu alanı sil.
    del config["latex_converter"][field]

    # Değiştirilmiş yapılandırmayı kaydet.
    prompt_config.write_text(
        yaml.safe_dump(config),
        encoding="utf-8"
    )

    with pytest.raises(PromptConfigurationError):
        PromptBuilder(config_path=prompt_config)


@pytest.mark.parametrize(
    "template",
    [
        "{user_input}",
        "{user_input} {format_options} {unknown}",
        "{user_input",
        "{user_input!r} {format_options}"
    ]
)
def test_invalid_user_template(prompt_config, template):
    """Geçersiz dinamik prompt şablonlarını test eder."""

    config = yaml.safe_load(
        prompt_config.read_text(encoding="utf-8")
    )

    # Şablonu hatalı bir şablon ile değiştir.
    config["latex_converter"]["user_prompt_template"] = template

    prompt_config.write_text(
        yaml.safe_dump(config),
        encoding="utf-8"
    )

    with pytest.raises(PromptConfigurationError):
        PromptBuilder(config_path=prompt_config)


@pytest.mark.parametrize(
    "examples",
    [
        None,
        [],
        ["Invalid example"],
        [{"input": "Example without output"}]
    ]
)
def test_invalid_few_shot_examples(prompt_config, examples):
    """Hatalı veya eksik few-shot örneklerini test eder."""

    config = yaml.safe_load(
        prompt_config.read_text(encoding="utf-8")
    )

    # Geçerli örnekleri hatalı örneklerle değiştir.
    config["latex_converter"]["few_shot_examples"] = examples

    prompt_config.write_text(
        yaml.safe_dump(config),
        encoding="utf-8"
    )

    with pytest.raises(PromptConfigurationError):
        PromptBuilder(config_path=prompt_config)


@pytest.mark.parametrize(
    "user_input",
    ["", "   ", None]
)
def test_invalid_user_input(prompt_config, user_input):
    """Boş ve geçersiz kullanıcı girdilerini test eder."""

    builder = PromptBuilder(config_path=prompt_config)

    with pytest.raises(
        ValueError,
        match="kullanıcı girdisi boş olamaz"
    ):
        builder.build_user_prompt(user_input)


@pytest.mark.parametrize(
    "format_options",
    ["", 123]
)
def test_invalid_format_options(prompt_config, format_options):
    """Geçersiz biçim tercihlerini test eder."""

    builder = PromptBuilder(config_path=prompt_config)

    with pytest.raises(
        ValueError,
        match="Biçim tercihi geçersiz"
    ):
        builder.build_user_prompt(
            user_input="x²",
            format_options=format_options
        )


@pytest.mark.parametrize(
    "output",
    [
        r"\(x^2\)",
        {"latex": "", "warnings": []},
        {"latex": "x"},
        {"latex": "x", "warnings": "Invalid warning"},
        {"latex": "x", "warnings": [], "success": True}
    ]
)
def test_invalid_structured_few_shot_output(prompt_config, output):
    """Geçersiz yapılandırılmış few-shot çıktılarını test eder."""

    # Geçerli test yapılandırmasını oku.
    config = yaml.safe_load(
        prompt_config.read_text(encoding="utf-8")
    )

    # İlk örneğin çıktısını geçersiz bir veriyle değiştir.
    config["latex_converter"]["few_shot_examples"][0]["output"] = (
        output
    )

    # Geçersiz yapılandırmayı kaydet.
    prompt_config.write_text(
        yaml.safe_dump(config, allow_unicode=True),
        encoding="utf-8"
    )

    # PromptBuilder oluşturulurken hatanın tespit edilmesini bekle.
    with pytest.raises(
        PromptConfigurationError,
        match="output alanı geçersiz"
    ):
        PromptBuilder(config_path=prompt_config)
