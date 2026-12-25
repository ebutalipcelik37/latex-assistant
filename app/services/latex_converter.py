
from app.generation.llm_client import LLMClient, LLMResponse
from app.generation.prompt_builder import PromptBuilder
from dataclasses import dataclass

from pydantic import ValidationError

from app.models.latex_output import LaTeXOutput
from app.validation.latex_validator import (
    LaTeXValidator,
    LaTeXValidationIssue
)

@dataclass(frozen=True)
class LaTeXConversionResult:
    """Başarılı LaTeX dönüşümünün yapılandırılmış sonucu."""

    # Modelin ürettiği doğrulanmış akademik içerik.
    output: LaTeXOutput

    # Ham API yanıtı ve teknik bilgiler.
    response: LLMResponse

class LaTeXConversionError(RuntimeError):
    """Tamamlanamayan LaTeX dönüşümlerini temsil eder."""

    def __init__(self, response: LLMResponse):
        """Tamamlanamayan model yanıtını saklar."""

        # Hata durumunda model yanıtı ve token bilgileri kaybolmasın.
        self.response = response

        # Hata mesajını üst sınıfa ilet.
        super().__init__(
            "LaTeX dönüşümü tamamlanamadı. "
            f"Bitiş nedeni: {response.finish_reason}"
        )

class LaTeXOutputValidationError(RuntimeError):
    """Yapılandırılmış model yanıtının geçersiz olmasını temsil eder."""

    def __init__(
        self,
        response: LLMResponse,
        validation_error: ValidationError
    ):
        """Ham model yanıtını ve doğrulama hatasını saklar."""

        self.response = response
        self.validation_error = validation_error

        super().__init__(
            "LaTeX yanıtı yapılandırılmış çıktı modeline uymuyor."
        )

class LaTeXSyntaxValidationError(RuntimeError):
    """Temel LaTeX yapısal doğrulama hatalarını temsil eder."""

    def __init__(
        self,
        response: LLMResponse,
        output: LaTeXOutput,
        issues: list[LaTeXValidationIssue]
    ):
        """Model yanıtını, çıktıyı ve tespit edilen sorunları saklar."""

        self.response = response
        self.output = output
        self.issues = issues

        super().__init__(
            "LaTeX çıktısı temel sözdizimi kontrolünden geçemedi."
        )

class LaTeXConverter:
    """Akademik içeriğin LaTeX biçimine dönüşümünü yönetir."""

    def __init__(
        self,
        prompt_builder: PromptBuilder | None = None,
        llm_client: LLMClient | None = None,
        validator: LaTeXValidator | None = None
    ):
        """Dönüşüm servisinin bağımlılıklarını hazırlar."""

        # Dependency Injection:
        # PromptBuilder dışarıdan verilmişse mevcut nesneyi kullan.
        # Verilmemişse varsayılan PromptBuilder nesnesini oluştur.
        self.prompt_builder = (
            prompt_builder
            if prompt_builder is not None
            else PromptBuilder()
        )

        # LLMClient dışarıdan verilmişse mevcut nesneyi kullan.
        # Verilmemişse varsayılan LLMClient nesnesini oluştur.
        self.llm_client = (
            llm_client
            if llm_client is not None
            else LLMClient()
        )

        # LaTeXValidator dışarıdan verilmişse mevcut nesneyi kullan.
        # Verilmemişse varsayılan LaTeXValidator nesnesini oluştur.
        self.validator = (
            validator
            if validator is not None
            else LaTeXValidator()
        )

    def convert(
        self,
        user_input: str,
        format_options: str | None = None
    ) -> LaTeXConversionResult:
        """Kullanıcı içeriğini LaTeX biçimine dönüştürür."""

        # PromptBuilder ile system, few-shot ve
        # gerçek kullanıcı mesajlarını hazırla.
        messages = self.prompt_builder.build_messages(
            user_input=user_input,
            format_options=format_options
        )

        # Hazırlanan mesajları LLMClient aracılığıyla modele gönder.
        response = self.llm_client.generate(
            messages=messages,
            response_model=LaTeXOutput
        )

        # Model yanıtının tamamlanıp tamamlanmadığını kontrol et.

        # Model yanıtının tamamlanıp tamamlanmadığını kontrol et.
        if not response.is_complete:
            raise LaTeXConversionError(response)

        # Ham JSON yanıtını Pydantic modeliyle doğrula.
        try:
            output = LaTeXOutput.model_validate_json(
                response.content
            )

        except ValidationError as exc:
            raise LaTeXOutputValidationError(
                response=response,
                validation_error=exc
            ) from exc

        # Doğrulanmış LaTeX içeriğinin temel yapısal
        # doğrulamasını gerçekleştir.
        issues = self.validator.validate(output.latex)

        # Yapısal sorun tespit edildiyse hata oluştur.
        if issues:
            raise LaTeXSyntaxValidationError(
                response=response,
                output=output,
                issues=issues
            )

        # Doğrulanmış içeriği ve teknik bilgileri birleştir.
        return LaTeXConversionResult(
            output=output,
            response=response
        )

