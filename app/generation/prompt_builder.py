
from pathlib import Path
from string import Formatter
from pydantic import ValidationError

from app.models.latex_output import LaTeXOutput
import yaml


class PromptConfigurationError(ValueError):
    """Prompt yapılandırmasıyla ilgili hataları temsil eder."""


class PromptBuilder:
    """LaTeX Converter için LLM mesajlarını hazırlar."""

    def __init__(
        self,
        config_path: Path | None = None
    ):
        """Prompt yapılandırmasını yükler ve doğrular."""

        # Projenin ana dizinini belirle.
        project_root = Path(__file__).resolve().parents[2]

        # Özel bir dosya yolu belirtilmemişse
        # varsayılan prompts.yaml dosyasını kullan.
        if config_path is None:
            config_path = project_root / "config" / "prompts.yaml"

        # YAML yapılandırmasını yükle.
        self.settings = self._load_settings(config_path)

        # Yüklenen yapılandırmanın geçerli olduğunu doğrula.
        self._validate_settings()

    def _load_settings(self, config_path: Path) -> dict:
        """YAML dosyasını okur ve LaTeX Converter bölümünü döndürür."""

        try:
            # Türkçe ve matematiksel karakterleri korumak için
            # dosyayı UTF-8 kodlamasıyla aç.
            with open(config_path, "r", encoding="utf-8") as file:
                config = yaml.safe_load(file)

        except OSError as exc:
            raise PromptConfigurationError(
                "Prompt yapılandırma dosyası okunamadı."
            ) from exc

        except yaml.YAMLError as exc:
            raise PromptConfigurationError(
                "Prompt YAML dosyasının sözdizimi hatalı."
            ) from exc

        # YAML ana yapısının bir sözlük olduğunu kontrol et.
        if not isinstance(config, dict):
            raise PromptConfigurationError(
                "Prompt yapılandırması geçersiz."
            )

        # LaTeX Converter bölümünü al.
        settings = config.get("latex_converter")

        # İlgili bölümün mevcut ve geçerli olduğunu kontrol et.
        if not isinstance(settings, dict):
            raise PromptConfigurationError(
                "latex_converter bölümü bulunamadı veya geçersiz."
            )

        return settings

    def _validate_settings(self) -> None:
        """Zorunlu prompt alanlarını ve örnekleri doğrular."""

        # Boş olmayan metin olması gereken zorunlu alanlar.
        required_text_fields = [
            "system_prompt",
            "user_prompt_template",
            "default_format_options"
        ]

        # Her zorunlu alanı kontrol et.
        for field in required_text_fields:
            value = self.settings.get(field)

            if not isinstance(value, str) or not value.strip():
                raise PromptConfigurationError(
                    f"Eksik veya geçersiz prompt alanı: {field}"
                )

        # Dinamik prompt şablonunu al.
        template = self.settings["user_prompt_template"]

        # Şablonda kullanılmasına izin verilen yer tutucular.
        expected_fields = {"user_input", "format_options"}

        try:
            # Python Formatter ile şablonu bileşenlerine ayır.
            parsed_fields = list(Formatter().parse(template))

        except ValueError as exc:
            raise PromptConfigurationError(
                "User Prompt şablonunun sözdizimi hatalı."
            ) from exc

        # Şablon içerisindeki gerçek yer tutucuları belirle.
        actual_fields = set()

        for _, field, format_spec, conversion in parsed_fields:

            # Sabit metinleri atla.
            if field is None:
                continue

            # Yalnızca belirlediğimiz basit alanlara izin ver.
            if (
                field not in expected_fields
                or format_spec
                or conversion
            ):
                raise PromptConfigurationError(
                    f"Geçersiz şablon alanı: {field}"
                )

            actual_fields.add(field)

        # Gerekli iki yer tutucunun da mevcut olduğunu doğrula.
        if actual_fields != expected_fields:
            raise PromptConfigurationError(
                "User Prompt şablonunun gerekli alanları eksik."
            )

        # Few-shot örneklerini al.
        examples = self.settings.get("few_shot_examples")

        # Örneklerin boş olmayan bir liste olduğunu kontrol et.
        if not isinstance(examples, list) or not examples:
            raise PromptConfigurationError(
                "Few-shot örnekleri bulunamadı veya geçersiz."
            )

        
        # Doğrulanmış ve JSON biçimine dönüştürülmüş
        # few-shot örneklerini saklamak için liste oluştur.
        self._few_shot_examples: list[dict[str, str]] = []

        # Her örneğin girdi ve çıktı alanlarını kontrol et.
        for index, example in enumerate(examples, start=1):

            if not isinstance(example, dict):
                raise PromptConfigurationError(
                    f"Geçersiz few-shot örneği: {index}"
                )

            # Örnek girdinin boş olmayan bir metin
            # olduğunu doğrula.
            input_text = example.get("input")

            if not isinstance(input_text, str) or not input_text.strip():
                raise PromptConfigurationError(
                    f"{index}. örneğin input alanı geçersiz."
                )

            # Yapılandırılmış çıktıyı Pydantic ile doğrula.
            try:
                output = LaTeXOutput.model_validate(
                    example.get("output")
                )

            except ValidationError as exc:
                raise PromptConfigurationError(
                    f"{index}. örneğin output alanı geçersiz."
                ) from exc

            # Doğrulanmış çıktıyı JSON metnine dönüştür
            # ve mesaj üretiminde kullanılmak üzere sakla.
            self._few_shot_examples.append({
                "input": input_text,
                "output": output.model_dump_json()
            })


    def build_user_prompt(
        self,
        user_input: str,
        format_options: str | None = None
    ) -> str:
        """Kullanıcı girdisinden dinamik User Prompt oluşturur."""

        # Kullanıcı girdisinin boş olmadığını kontrol et.
        if not isinstance(user_input, str) or not user_input.strip():
            raise ValueError(
                "Dönüştürülecek kullanıcı girdisi boş olamaz."
            )

        # Özel biçim tercihi verilmediyse varsayılanı kullan.
        if format_options is None:
            format_options = self.settings["default_format_options"]

        # Biçim tercihinin geçerli bir metin olduğunu kontrol et.
        if not isinstance(format_options, str) or not format_options.strip():
            raise ValueError(
                "Biçim tercihi geçersiz."
            )

        # Dinamik User Prompt şablonunu al.
        template = self.settings["user_prompt_template"]

        # Yer tutuculara gerçek değerleri yerleştir.
        return template.format(
            user_input=user_input,
            format_options=format_options
        )

    def build_messages(
        self,
        user_input: str,
        format_options: str | None = None
    ) -> list[dict[str, str]]:
        """System, few-shot ve gerçek kullanıcı mesajlarını hazırlar."""

        # Gerçek kullanıcı mesajını hazırla ve girdiyi doğrula.
        user_message = self.build_user_prompt(
            user_input=user_input,
            format_options=format_options
        )

        # Mesaj listesine System Prompt ile başla.
        messages = [
            {
                "role": "system",
                "content": self.settings["system_prompt"]
            }
        ]

        # Few-shot örneklerini sırayla mesaj listesine ekle.
        for example in self._few_shot_examples:

            # Örnek kullanıcı mesajını aynı prompt şablonuyla oluştur.
            messages.append({
                "role": "user",
                "content": self.build_user_prompt(example["input"])
            })

            # Beklenen örnek yanıtı assistant mesajı olarak ekle.
            messages.append({
                "role": "assistant",
                "content": example["output"]
            })

        # Gerçek kullanıcı mesajını listenin sonuna ekle.
        messages.append({
            "role": "user",
            "content": user_message
        })

        # Modelin kullanabileceği mesaj listesini döndür.
        return messages
