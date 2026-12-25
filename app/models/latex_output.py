
from pydantic import BaseModel, ConfigDict, field_validator


class LaTeXOutput(BaseModel):
    """Model tarafından üretilen yapılandırılmış LaTeX çıktısı."""

    # Veri türlerinin otomatik dönüştürülmesini sınırlandır.
    # Şemada tanımlanmayan ek alanları reddet.
    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    # Dönüştürülmüş LaTeX içeriği.
    latex: str

    # Model tarafından bildirilen uyarılar.
    # Uyarı yoksa boş liste kullanılmalıdır.
    warnings: list[str]

    @field_validator("latex")
    @classmethod
    def validate_latex(cls, value: str) -> str:
        """LaTeX çıktısının boş olmadığını doğrular."""

        # Boş veya yalnızca boşluk karakterlerinden
        # oluşan çıktıları reddet.
        if not value.strip():
            raise ValueError("LaTeX çıktısı boş olamaz.")

        # Orijinal LaTeX içeriğini değiştirmeden döndür.
        return value
