
import os
from pathlib import Path
from time import perf_counter
from dataclasses import dataclass
from pydantic import BaseModel
import groq
import yaml
from dotenv import load_dotenv
from groq import Groq


class LLMConfigurationError(ValueError):
    """LLM yapılandırmasıyla ilgili hataları temsil eder."""


class LLMRequestError(RuntimeError):
    """LLM API isteği sırasında oluşan hataları temsil eder."""


@dataclass(frozen=True)
class LLMResponse:
    """Dil modelinden alınan yanıtın standart veri yapısı."""

    content: str | None
    model: str
    input_tokens: int | None
    output_tokens: int | None
    total_tokens: int | None
    elapsed_time: float
    finish_reason: str

    @property
    def is_complete(self) -> bool:
        """Yanıtın normal tamamlanıp tamamlanmadığını kontrol eder."""

        return (
            self.finish_reason == "stop"
            and bool(self.content and self.content.strip())
        )


class LLMClient:
    """Groq API üzerinden dil modeli ile iletişim kurar."""

    def __init__(self, config_path: Path | None = None):
        """Model ayarlarını ve API istemcisini hazırlar."""

        # Projenin ana dizinini belirle.
        project_root = Path(__file__).resolve().parents[2]

        # Özel bir yapılandırma yolu verilmemişse
        # varsayılan app.yaml dosyasını kullan.
        if config_path is None:
            config_path = project_root / "config" / "app.yaml"

        # YAML dosyasındaki LLM ayarlarını oku ve doğrula.
        self.settings = self._load_settings(config_path)

        # Gizli API anahtarını ortam değişkenlerinden yükle.
        load_dotenv(project_root / ".env")

        api_key = os.getenv("GROQ_API_KEY")

        # API anahtarı tanımlanmamışsa işlemi durdur.
        if not api_key or not api_key.strip():
            raise LLMConfigurationError(
                "GROQ_API_KEY bulunamadı."
            )

        # Groq API istemcisini oluştur.
        self.client = Groq(
            api_key=api_key,
            timeout=self.settings["timeout_seconds"]
        )

    def _load_settings(self, config_path: Path) -> dict:
        """YAML dosyasını okur ve LLM ayarlarını doğrular."""

        try:
            # Yapılandırma dosyasını oku.
            with open(config_path, "r", encoding="utf-8") as file:
                config = yaml.safe_load(file)

        except OSError as exc:
            raise LLMConfigurationError(
                "Yapılandırma dosyası okunamadı."
            ) from exc

        except yaml.YAMLError as exc:
            raise LLMConfigurationError(
                "YAML dosyasının sözdizimi hatalı."
            ) from exc

        # Ana yapılandırmanın geçerliliğini kontrol et.
        if not isinstance(config, dict):
            raise LLMConfigurationError(
                "Yapılandırma dosyası geçersiz."
            )

        settings = config.get("llm")

        if not isinstance(settings, dict):
            raise LLMConfigurationError(
                "YAML dosyasında llm bölümü bulunamadı."
            )

        # Zorunlu parametreleri tanımla.
        required_keys = [
            "model",
            "temperature",
            "reasoning_effort",
            "max_completion_tokens",
            "timeout_seconds"
        ]

        # Eksik model parametrelerini belirle.
        for key in required_keys:
            if key not in settings:
                raise LLMConfigurationError(
                    f"Eksik model parametresi: {key}"
                )

        # Model adını doğrula.
        model = settings["model"]

        if not isinstance(model, str) or not model.strip():
            raise LLMConfigurationError(
                "Model adı geçersiz."
            )

        # Temperature değerini doğrula.
        temperature = settings["temperature"]

        if type(temperature) not in (int, float) or not (
            0 <= temperature <= 2
        ):
            raise LLMConfigurationError(
                "Temperature 0 ile 2 arasında olmalıdır."
            )

        # GPT-OSS modelinin akıl yürütme seviyesini doğrula.
        if settings["reasoning_effort"] not in (
            "low", "medium", "high"
        ):
            raise LLMConfigurationError(
                "Reasoning effort geçersiz."
            )

        # Maksimum çıktı token sayısını doğrula.
        max_tokens = settings["max_completion_tokens"]

        if type(max_tokens) is not int or max_tokens <= 0:
            raise LLMConfigurationError(
                "Maksimum token sayısı pozitif tam sayı olmalıdır."
            )

        # Timeout süresini doğrula.
        timeout = settings["timeout_seconds"]

        if type(timeout) not in (int, float) or not (
            0 < timeout < float("inf")
        ):
            raise LLMConfigurationError(
                "Timeout pozitif ve sonlu bir sayı olmalıdır."
            )

        return settings

    def generate(
        self,
        messages: list[dict[str, str]],*,response_model:type[BaseModel] | None = None
    ) -> LLMResponse:
        """Hazırlanmış mesaj listesini modele gönderir ve yanıtı döndürür."""

        # Mesajların boş olmayan bir liste olduğunu doğrula.
        if not isinstance(messages, list) or not messages:
            raise ValueError(
                "Mesaj listesi boş veya geçersiz."
            )

        # Uygulamamızın desteklediği mesaj rollerini tanımla.
        allowed_roles = ("system", "user", "assistant")

        # API isteğinden önce her mesajı doğrula.
        for index, message in enumerate(messages, start=1):

            # Her mesaj bir sözlük olmalıdır.
            if not isinstance(message, dict):
                raise ValueError(
                    f"{index}. mesaj geçersiz."
                )

            # Mesajın gerekli alanlarını kontrol et.
            if set(message.keys()) != {"role", "content"}:
                raise ValueError(
                    f"{index}. mesajın alanları geçersiz."
                )

            # Mesaj rolünün desteklendiğini doğrula.
            role = message["role"]

            if role not in allowed_roles:
                raise ValueError(
                    f"{index}. mesajın rolü geçersiz."
                )

            # Mesaj içeriğinin boş olmayan bir metin olduğunu doğrula.
            content = message["content"]

            if not isinstance(content, str) or not content.strip():
                raise ValueError(
                    f"{index}. mesajın içeriği boş veya geçersiz."
                )


        # API isteğine eklenecek isteğe bağlı parametreler.
        request_options = {}

        # Yapılandırılmış yanıt modeli verilmişse
        # JSON Schema tabanlı Strict Mode kullan.
        if response_model is not None:

            # Parametre olarak bir Pydantic sınıfı verildiğini doğrula.
            if not isinstance(response_model, type) or not issubclass(
                response_model, BaseModel
            ):
                raise ValueError(
                    "response_model bir Pydantic BaseModel sınıfı olmalıdır."
                )

            # Pydantic modelinden JSON Schema üret.
            request_options["response_format"] = {
                "type": "json_schema",
                "json_schema": {
                    "name": response_model.__name__,
                    "strict": True,
                    "schema": response_model.model_json_schema()
                }
            }
        # Yanıt süresini ölçmeye başla.
        start_time = perf_counter()

        # Groq API üzerinden dil modeline istek gönder.
        try:
            response = self.client.chat.completions.create(
                model=self.settings["model"],
                messages=messages,
                temperature=self.settings["temperature"],
                reasoning_effort=self.settings["reasoning_effort"],
                max_completion_tokens=self.settings[
                    "max_completion_tokens"
                ],
                stream=False,
                **request_options
            )

        except groq.AuthenticationError as exc:
            raise LLMRequestError(
                "Groq API kimlik doğrulaması başarısız."
            ) from exc

        except groq.RateLimitError as exc:
            raise LLMRequestError(
                "Groq API kullanım limitine ulaşıldı."
            ) from exc

        except groq.APITimeoutError as exc:
            raise LLMRequestError(
                "Groq API yanıt süresi aşıldı."
            ) from exc

        except groq.APIConnectionError as exc:
            raise LLMRequestError(
                "Groq API bağlantısı kurulamadı."
            ) from exc

        except groq.APIError as exc:
            raise LLMRequestError(
                "Groq API isteği başarısız."
            ) from exc

        # Geçen süreyi hesapla.
        elapsed_time = perf_counter() - start_time

        # Model yanıtını ve token bilgilerini al.
        choice = response.choices[0]
        usage = response.usage

        # Sonucu standart veri yapımız ile döndür.
        return LLMResponse(
            content=choice.message.content,
            model=response.model,
            input_tokens=usage.prompt_tokens if usage else None,
            output_tokens=usage.completion_tokens if usage else None,
            total_tokens=usage.total_tokens if usage else None,
            elapsed_time=elapsed_time,
            finish_reason=choice.finish_reason
        )
