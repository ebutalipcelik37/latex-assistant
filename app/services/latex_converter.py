
from app.generation.llm_client import LLMClient, LLMResponse
from app.generation.prompt_builder import PromptBuilder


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


class LaTeXConverter:
    """Akademik içeriğin LaTeX biçimine dönüşümünü yönetir."""

    def __init__(
        self,
        prompt_builder: PromptBuilder | None = None,
        llm_client: LLMClient | None = None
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

    def convert(
        self,
        user_input: str,
        format_options: str | None = None
    ) -> LLMResponse:
        """Kullanıcı içeriğini LaTeX biçimine dönüştürür."""

        # PromptBuilder ile system, few-shot ve
        # gerçek kullanıcı mesajlarını hazırla.
        messages = self.prompt_builder.build_messages(
            user_input=user_input,
            format_options=format_options
        )

        # Hazırlanan mesajları LLMClient aracılığıyla modele gönder.
        response = self.llm_client.generate(
            messages=messages
        )

        # Model yanıtının tamamlanıp tamamlanmadığını kontrol et.
        if not response.is_complete:
            raise LaTeXConversionError(response)

        # LaTeX içeriğini ve model yanıt bilgilerini döndür.
        return response
