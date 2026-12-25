
import argparse
import hashlib
import json

from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

import yaml

from app.generation.llm_client import LLMRequestError

from app.services.latex_converter import (
    LaTeXConverter,
    LaTeXConversionError
)

from app.generation.llm_client import (
    LLMResponse,
    LLMRequestError
)

from app.services.latex_converter import (
    LaTeXConverter,
    LaTeXConversionError,
    LaTeXOutputValidationError,
    LaTeXSyntaxValidationError
)

from app.models.latex_output import LaTeXOutput

# Proje ve veri seti yollarını belirle.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT / "data" / "evals" / "latex_cases.yaml"
)

RESULTS_DIR = PROJECT_ROOT / "data" / "evals" / "results"


def load_dataset() -> dict:
    """Test veri setini yükler ve doğrular."""

    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    # Veri setinin temel yapısını kontrol et.
    if not isinstance(data, dict):
        raise ValueError("Değerlendirme veri seti geçersiz.")

    if not isinstance(data.get("dataset"), dict):
        raise ValueError("Veri seti bilgileri bulunamadı.")

    cases = data.get("cases")

    if not isinstance(cases, list) or not cases:
        raise ValueError("Test senaryoları bulunamadı.")

    seen_ids = set()

    # Her test senaryosunun zorunlu alanlarını kontrol et.
    for case in cases:

        if not isinstance(case, dict):
            raise ValueError("Geçersiz test senaryosu.")

        for field in ("id", "category", "input"):

            value = case.get(field)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"Eksik veya geçersiz test alanı: {field}"
                )

        case_id = case["id"]

        # Aynı test kimliğinin birden fazla kullanılmasını engelle.
        if case_id in seen_ids:
            raise ValueError(
                f"Tekrarlanan test kimliği: {case_id}"
            )

        seen_ids.add(case_id)

        # Biçim tercihlerini doğrula.
        format_options = case.get("format_options")

        if format_options is not None and (
            not isinstance(format_options, str)
            or not format_options.strip()
        ):
            raise ValueError(
                f"{case_id}: Geçersiz biçim tercihi."
            )

        # Değerlendirme kriterlerini doğrula.
        expected = case.get("expected")

        if not isinstance(expected, dict):
            raise ValueError(
                f"{case_id}: Değerlendirme kriterleri eksik."
            )

        for criterion in ("content", "latex", "instructions"):

            value = expected.get(criterion)

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{case_id}: Eksik kriter: {criterion}"
                )

    return data


def file_hash(path: Path) -> str:
    """Dosyanın SHA-256 özetini hesaplar."""

    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_report(report: dict, output_path: Path) -> None:
    """Değerlendirme sonuçlarını JSON dosyasına kaydeder."""

    output_path.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

def serialize_response(response: LLMResponse) -> dict:
    """LLM yanıtını JSON kaydına uygun bir sözlüğe dönüştürür."""

    # Dataclass nesnesini Python sözlüğüne dönüştür.
    response_data = asdict(response)

    # Hesaplanan property değerini de sözlüğe ekle.
    response_data["is_complete"] = response.is_complete

    return response_data

def evaluate_case(
    converter: LaTeXConverter,
    case: dict
) -> dict:
    """Tek bir test senaryosunu çalıştırır."""

    # Test girdisini ve değerlendirme kriterlerini sakla.
    result = {
        "id": case["id"],
        "category": case["category"],
        "input": case["input"],
        "format_options": case.get("format_options"),
        "expected": case["expected"],
        "status": None,
        "response": None,
        "output": None,
        "error": None,
        "validation_stage": None,
        "validation_errors": [],

        # Puanlar daha sonra insan değerlendirmesiyle doldurulur.
        "scores": {
            "content": None,
            "latex": None,
            "instructions": None
        }
    }

    try:

        # ÖNEMLİ:
        # Yalnızca kullanıcı girdisi ve biçim tercihi
        # modele gönderilir. Beklenen kriterler gönderilmez.
        conversion = converter.convert(
            user_input=case["input"],
            format_options=case.get("format_options")
        )

        # Ham API yanıtını ve teknik bilgileri sakla.
        result["response"] = serialize_response(
            conversion.response
        )

        # Doğrulanmış Pydantic modelini sözlüğe dönüştür.
        result["output"] = conversion.output.model_dump(
            mode="json"
        )

        result["status"] = "completed"


    except LaTeXConversionError as exc:

        # Tamamlanmamış API yanıtını kaydet.
        result["response"] = serialize_response(exc.response)

        result["status"] = "incomplete"
        result["error"] = str(exc)

    except LaTeXOutputValidationError as exc:

        # Geçersiz fakat tamamlanmış API yanıtını kaydet.
        result["response"] = serialize_response(exc.response)

        result["status"] = "validation_error"
        result["validation_stage"] = "schema"
        result["error"] = str(exc)

        # Pydantic doğrulama hatalarının ayrıntılarını sakla.
        result["validation_errors"] = exc.validation_error.errors(
            include_url=False,
            include_context=False,
            include_input=False
        )

    except LaTeXSyntaxValidationError as exc:

        # Ham API yanıtını ve teknik bilgileri koru.
        result["response"] = serialize_response(exc.response)

        # İncelenebilmesi için yapısal kontrolü geçemeyen
        # LaTeX çıktısını da kaydet.
        result["output"] = exc.output.model_dump(mode="json")

        result["status"] = "validation_error"
        result["validation_stage"] = "latex"
        result["error"] = str(exc)

        # LaTeX doğrulama sorunlarını kayıt biçimine dönüştür.
        result["validation_errors"] = [
            {
                "type": issue.code,
                "msg": issue.message,
                "position": issue.position
            }
            for issue in exc.issues
        ]


    except LLMRequestError as exc:

        # API bağlantısı veya hizmet hatasını kaydet.
        result["status"] = "api_error"
        result["error"] = str(exc)


    return result


def update_summary(report: dict) -> None:
    """Mevcut test sonuçlarından bir çalışma özeti oluşturur."""

    results = report["results"]

    completed = sum(
        result["status"] == "completed"
        for result in results
    )

    incomplete = sum(
        result["status"] == "incomplete"
        for result in results
    )

    validation_errors = sum(
    result["status"] == "validation_error"
    for result in results
    )

    schema_validation_errors = sum(
    result["status"] == "validation_error"
    and result.get("validation_stage") == "schema"
    for result in results
    )

    latex_validation_errors = sum(
        result["status"] == "validation_error"
        and result.get("validation_stage") == "latex"
        for result in results
    )

    api_errors = sum(
        result["status"] == "api_error"
        for result in results
    )

    report["summary"] = {
        "planned": report["planned_cases"],
        "attempted": len(results),
        "completed": completed,
        "incomplete": incomplete,
        "validation_errors": validation_errors,
        "schema_validation_errors": schema_validation_errors,
        "latex_validation_errors": latex_validation_errors,
        "api_errors": api_errors,
        "not_run": report["planned_cases"] - len(results)
    }


def run_evaluation(data: dict) -> int:
    """Bütün test senaryolarını sırayla çalıştırır."""

    # Tek bir dönüşüm servisi oluştur ve tekrar kullan.
    converter = LaTeXConverter()

    cases = data["cases"]

    # Her deney için benzersiz zaman bilgisi oluştur.
    now = datetime.now(timezone.utc)

    run_id = now.strftime("%Y%m%dT%H%M%S_%fZ")

    # Sonuç klasörü mevcut değilse oluştur.
    RESULTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = RESULTS_DIR / f"llm_only_{run_id}.json"

    # Deney sırasında kullanılan model ayarlarını kaydet.
    settings = converter.llm_client.settings

    model_settings = {
        key: settings[key]
        for key in (
            "model",
            "temperature",
            "reasoning_effort",
            "max_completion_tokens",
            "timeout_seconds"
        )
    }

    # Değerlendirme raporunun başlangıç yapısı.
    report = {
        "run_id": run_id,
        "created_at_utc": now.isoformat(),
        "method": "llm_only",
        "output_mode": "json_schema_strict",
        "output_schema": LaTeXOutput.model_json_schema(),
        "latex_validation": "basic_structural_checks_v1",
        "dataset": data["dataset"],
        "model_settings": model_settings,
        "dataset_sha256": file_hash(DATASET_PATH),
        "prompts_sha256": file_hash(
            PROJECT_ROOT / "config" / "prompts.yaml"
        ),
        "planned_cases": len(cases),
        "results": [],
        "summary": {}
    }

    update_summary(report)
    save_report(report, output_path)

    # Testleri tek tek gerçekleştir.
    for index, case in enumerate(cases, start=1):

        print(
            f"[{index}/{len(cases)}] "
            f"{case['id']} - {case['category']}"
        )

        result = evaluate_case(converter, case)

        # Sonucu rapora ekle.
        report["results"].append(result)

        # Her testin ardından raporu güncelle ve kaydet.
        update_summary(report)
        save_report(report, output_path)

        print(f"Status: {result['status']}")

        # API hatası meydana gelirse gereksiz yeni
        # API istekleri göndermeden değerlendirmeyi durdur.
        if result["status"] == "api_error":
            print(f"Error: {result['error']}")
            break

    # Genel değerlendirme özetini göster.
    print("\nEvaluation summary:")

    for key, value in report["summary"].items():
        print(f"{key}: {value}")

    print(f"\nResults saved to: {output_path}")

    # API hatası oluştuysa başarısız çıkış kodu döndür.
    if report["summary"]["api_errors"]:
        return 1

    return 0


def main() -> int:
    """Komut satırı üzerinden değerlendirmeyi başlatır."""

    parser = argparse.ArgumentParser(
        description="LaTeX Converter evaluation"
    )

    # API kullanmadan veri setini kontrol etme seçeneği.
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate dataset without API requests."
    )

    args = parser.parse_args()

    data = load_dataset()

    print(f"Dataset: {data['dataset']['name']}")
    print(f"Test count: {len(data['cases'])}")

    # Dry-run modunda gerçek model isteği gönderme.
    if args.dry_run:

        print("\nDry-run mode: No API requests.")

        for case in data["cases"]:
            print(f"{case['id']} - {case['category']}")

        print("\nDataset validation successful.")

        return 0

    # Gerçek değerlendirmeyi başlat.
    return run_evaluation(data)


if __name__ == "__main__":
    raise SystemExit(main())
