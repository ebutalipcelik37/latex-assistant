import pytest

from app.validation.latex_validator import LaTeXValidator


@pytest.fixture
def validator():
    """Testlerde kullanılacak doğrulayıcı nesnesini oluşturur."""

    return LaTeXValidator()


@pytest.mark.parametrize(
    "latex",
    [
        r"\frac{x}{y}",

        (
            r"\begin{figure}"
            r"\begin{center}"
            r"\includegraphics{velocity.png}"
            r"\end{center}"
            r"\end{figure}"
        ),

        r"Set \{x\} and error 2\%",

        "x % } \\end{align}\n{y}",

        r"\(x^2\) \[E=mc^2\]",

        r"\verb|{ \end{align}|",

        (
            "\\begin{verbatim}\n"
            "{ Unbalanced literal text\n"
            "\\end{verbatim}"
        ),

        r"\begin{align*} x+y=3 \end{align*}",

        r"\begin{tabular}{cc} a & b \\ \end{tabular}",

        "\\begin% comment\n{equation} x \\end{equation}"
    ]
)
def test_valid_latex(validator, latex):
    """Geçerli LaTeX örneklerinin reddedilmediğini test eder."""

    issues = validator.validate(latex)

    assert issues == []


@pytest.mark.parametrize(
    "latex, expected_code",
    [
        (r"\frac{x}{y", "unclosed_brace"),

        ("x}", "unexpected_closing_brace"),

        (
            r"\begin{align} x+y=3 \end{equation}",
            "environment_mismatch"
        ),

        (
            r"\end{equation}",
            "unexpected_environment_end"
        ),

        (
            r"\begin{equation} x+y=3",
            "unclosed_environment"
        ),

        (
            r"\[\)",
            "math_delimiter_mismatch"
        ),

        (
            r"\[E=mc^2",
            "unclosed_math"
        ),

        (
            r"\)",
            "unexpected_math_end"
        ),

        (
            "```latex\nE=mc^2\n```",
            "markdown_fence"
        ),

        (
            r"\verb|missing delimiter",
            "unclosed_verb"
        ),

        (
            "\\begin{verbatim}\nMissing closure",
            "unclosed_environment"
        ),

        (
            r"\begin equation",
            "invalid_environment"
        )
    ]
)
def test_invalid_latex(validator, latex, expected_code):
    """Geçersiz LaTeX örneklerinin doğru tanımlandığını test eder."""

    issues = validator.validate(latex)

    # En az bir doğrulama sorunu bulunmalıdır.
    assert issues

    # Beklenen hata türü tespit edilmiş olmalıdır.
    assert any(
        issue.code == expected_code
        for issue in issues
    )

    # Hataların ilişkili metin konumları geçerli olmalıdır.
    assert all(
        0 <= issue.position < len(latex)
        for issue in issues
    )