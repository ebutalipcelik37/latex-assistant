# LaTeX Assistant

**RAG Tabanlı Akademik LaTeX ve Referans Asistanı**

## 1. Project Overview

LaTeX Assistant, akademik metinlerin ve matematiksel
ifadelerin LaTeX biçimine dönüştürülmesini ve
bibliyografik kaynakların hedef referans kurallarına
göre düzenlenmesini amaçlayan bir GenAI / RAG
uygulamasıdır.

Proje iki temel modülden oluşacak şekilde
tasarlanmıştır:

- LaTeX Converter
- Reference Formatter

Projenin temel hedefi, akademik yayın hazırlama
süreçlerini destekleyen modüler, açıklanabilir,
tekrar üretilebilir ve L3 seviyesinde çalışan
bir MVP geliştirmektir.

## 2. Problem Definition

### Problem

Akademik içeriklerin LaTeX biçimine dönüştürülmesi,
matematiksel ifadelerin doğru kodlanması ve
kaynakçaların dergi kurallarına göre düzenlenmesi
zaman alan işlemlerdir.

Genel amaçlı büyük dil modelleri bu işlemlerde
yardımcı olabilmekle birlikte, dergiye özgü
kuralların uygulanmasında, matematiksel içeriğin
korunmasında ve bibliyografik bilgilerin
doğruluğunda hatalar yapabilmektedir.

### Why This Problem Matters

Akademik doküman hazırlama ve farklı yayıncıların
biçimlendirme kurallarına uyum sağlama işlemlerinin
kolaylaştırılması, araştırmacıların bilimsel
içeriğe daha fazla zaman ayırmasını sağlayabilir.

RAG yaklaşımı sayesinde güncel veya dergiye özgü
kuralların model yeniden eğitilmeden kullanılabilmesi
hedeflenmektedir.

### Target User / Use Case

- Akademisyenler
- Araştırmacılar
- Lisansüstü öğrenciler
- LaTeX kullanan üniversite öğrencileri
- Bilimsel yayın hazırlayan kullanıcılar

## 3. Solution Approach

Mevcut çalışan akış LLM-only LaTeX Converter'dır. Güvenilir akademik dokümanlardan kural getiren RAG altyapısı sonraki aşamalarda eklenecektir.

### Implemented Architecture — LLM-only

```mermaid
flowchart TD
    A[User Input and Format Options] --> B[LaTeXConverter]
    C[config/prompts.yaml] --> D[PromptBuilder]
    B --> D
    D --> E[System + Few-shot + User Messages]
    E --> F[LLMClient.generate]
    G[config/app.yaml] --> F
    S[LaTeXOutput JSON Schema] --> F
    F --> H[Groq API / GPT-OSS 120B]
    H --> I[LLMResponse / Raw JSON]
    I --> J{Response complete?}
    J -->|Yes| K{Pydantic validation}
    J -->|No| L[LaTeXConversionError]
    K -->|Invalid| M[LaTeXOutputValidationError]
    K -->|Valid| N{LaTeXValidator}
    N -->|Invalid| O[LaTeXSyntaxValidationError]
    N -->|Valid| P[LaTeXConversionResult]
```

- `PromptBuilder`: YAML doğrulama, dinamik şablon ve beş yapılandırılmış few-shot örneği; toplam 12 mesaj.
- `LLMClient`: API ve model ayarları; tek `generate(messages, response_model=...)` arayüzü. İsteğe bağlı Pydantic modelinden JSON Schema üretilir ve Groq strict mode kullanılır.
- `LLMResponse`: Ham JSON, model, token, geçen süre ve tamamlanma bilgisi korunur.
- `LaTeXOutput`: Zorunlu `latex: str` ve `warnings: list[str]` alanları; katı tip, ek alan yasağı ve boş LaTeX kontrolü.
- `LaTeXValidator`: Temel LaTeX yapısal kontrolleri; derleyici değildir.
- `LaTeXConverter`: Dependency Injection ile akışı yönetir; doğrulama sonucunda `LaTeXConversionResult.output` ve `.response` üzerinden içerik ve teknik bilgiyi ayırır.
- Evaluation: YAML pilot veri seti, ham JSON ve doğrulanmış çıktı, hata türleri, manuel üç kriterli puanlama.

### Architecture Summary — Planned RAG

```mermaid
flowchart TD
    A[Academic Documents] --> B[Parsing and Preprocessing]
    B --> C[Chunking and Metadata]
    C --> D[Embedding]
    D --> E[Vector Store]
    F[User Input] --> G[Request Processing]
    G --> H{Generation Mode}
    H -->|LLM-only| J[Prompt Construction]
    H -->|RAG| I[Retrieval]
    E --> I
    I --> J
    J --> K[LLM Generation]
    K --> L[Output Validation]
    L --> M[LaTeX Output]
    L --> N[Reference and BibTeX Output]
```

Bu ikinci şema hedef mimaridir; retrieval ve Reference Formatter henüz tamamlanmamıştır; LaTeX Converter için yapılandırılmış çıktı ve temel doğrulama uygulanmıştır. RAG'ın katkısı Aşama 15'te bağımsız senaryolar üzerine karşılaştırmalı olarak ölçülecektir.

## 4. Tech Stack

| Component | Choice | Status |
|---|---|---|
| Language | Python 3.12.16 (3.12 family) | Implemented |
| Development Environment | Windows / VS Code | Confirmed |
| Dependency Management | uv / uv.lock | Implemented |
| Project Configuration | TOML | Implemented |
| Application Configuration | YAML / PyYAML | Implemented |
| Version Control | Git / GitHub | Implemented |
| LLM Integration | Groq Python SDK / API | Implemented |
| LLM Model | openai/gpt-oss-120b | Confirmed |
| API Key Management | python-dotenv / GROQ_API_KEY | Implemented |
| Prompt Engineering | YAML / few-shot message pairs | Implemented |
| Testing | pytest / unittest.mock | Implemented |
| Evaluation | YAML, JSON, manual scoring | Implemented (pilot) |
| RAG Framework | LangChain or alternative | Proposed |
| Document Parser | PyMuPDF | Proposed |
| Embedding | Sentence Transformers | Proposed |
| Vector DB | ChromaDB | Proposed |
| Structured Output | Pydantic 2.14.4 / JSON Schema Strict Mode | Implemented |
| LaTeX Validation | Python / temel yapısal kontroller | Implemented |
| UI / Interface | Streamlit | Proposed |

Başlangıç model ayarları `config/app.yaml` içinde: temperature 0.6, reasoning_effort medium, max_completion_tokens 2048, timeout_seconds 30.0. Gelecekteki bileşenler ilgili aşamalarda değerlendirilecektir.

## 5. Project Structure

### Current Folder Structure (v0.3.0 sürüm hazırlığı)

```text
latex-assistant/
├── app/
│   ├── __init__.py
│   ├── generation/
│   │   ├── __init__.py
│   │   ├── llm_client.py
│   │   └── prompt_builder.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── latex_output.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── latex_converter.py
│   └── validation/
│       ├── __init__.py
│       └── latex_validator.py
├── config/
│   ├── app.yaml
│   └── prompts.yaml
├── data/
│   └── evals/
│       ├── latex_cases.yaml
│       └── results/
│           └── llm_only_*.json
├── scripts/
│   └── evaluate_latex.py
├── tests/
│   ├── test_llm_client.py
│   ├── test_prompt_builder.py
│   ├── test_latex_converter.py
│   ├── test_latex_output.py
│   ├── test_latex_validator.py
│   └── test_evaluate_latex.py
├── README.md
├── PROJECT_CONTEXT.md
├── TASKS.md
├── DECISIONS.md
├── CHANGELOG.md
├── pyproject.toml
├── uv.lock
├── .python-version
└── .gitignore
```

Yerel .env ve .venv paylaşılmaz. Anahtar içermeyen .env.example dosyasının varlığı sürüm hazırlığında doğrulanacaktır. Şema doğrulanmış mevcut bileşenleri gösterir; ileride oluşturulacak klasörleri varmış gibi göstermez.

### Planned Folder Structure

Ingestion, retrieval, gelişmiş evaluation, bilgi tabanı veri klasörleri (raw/processed/chroma), kullanıcı arayüzü ve gerektiğinde docs/notebooks/retrieval.yaml ilgili aşamalarda eklenecektir.

### Folder Descriptions

- `app/`: Python kaynak kodları; generation, models, services ve validation katmanları.
- `config/`: Model ayarları ve promptlar.
- `data/evals/`: Pilot test girdileri ve gerçek değerlendirme sonuçları.
- `scripts/`: Değerlendirme betiği.
- `tests/`: Otomatik yazılım testleri.

### Project Documentation

- `PROJECT_CONTEXT.md`: Kapsam, hedefler, varsayımlar ve riskler.
- `DECISIONS.md`: Teknik ve mimari karar geçmişi.
- `TASKS.md`: Görev ve geliştirme takibi.
- `CHANGELOG.md`: Sürüm değişiklikleri.
- `README.md`: Tanıtım ve kullanım rehberi.

## 6. Setup

### Requirements

- Python 3.12
- uv
- Git
- İnternet bağlantısı

Geliştirme ortamı Python 3.12.16 ile
doğrulanmıştır.

### Installation

Projenin aktif geliştirme branch'ini klonlayın:

```bash
git clone -b student/ebutalib-celik https://github.com/ebutalipcelik37/latex-assistant.git
```

Proje klasörüne geçin:

```bash
cd latex-assistant
```

Gerekirse Python 3.12 sürümünü kurun:

```bash
uv python install 3.12
```

Proje bağımlılıklarını kilit dosyasına göre
senkronize edin:

```bash
uv sync --locked
```

### Environment Variables

Proje ana dizininde yerel bir `.env` dosyası oluşturun ve kendi Groq API anahtarınızı tanımlayın:

```dotenv
GROQ_API_KEY=
```

Boş değer yerine yalnızca kendi yerel dosyanızda gerçek anahtarı yazın. Alternatif olarak ortam değişkenini güvenli biçimde tanımlayabilirsiniz. Gerçek anahtar, `.env`, yerel çalışma ortamı ve hassas akademik belgeler Git'e gönderilmemelidir. API'ye iletilen içerikler için veri gizliliği ve paylaşım izinlerini kontrol edin.

## 7. Run Instructions

Python sürümü ve otomatik testler (gerçek API isteği yok):

```powershell
uv run --locked python --version
uv run --locked python -m pytest -v
```

Geliştirme ortamında son doğrulanan sonuç 111 passed (Aşama 6 sonundaki yerel regression testleri).

Gerçek LaTeX dönüşümü (geçerli API anahtarı gerekir):

```powershell
uv run --locked python -c "from app.services.latex_converter import LaTeXConverter; result = LaTeXConverter().convert('I = ∫₀¹ x e^(-x²) dx'); print(result.output.latex); print(result.output.warnings); print(result.response.total_tokens)"
```

Pilot veri setini API isteği olmadan doğrulamak:

```powershell
uv run --locked python -m scripts.evaluate_latex --dry-run
```

Gerçek model değerlendirmesini çalıştırmak:

```powershell
uv run --locked python -m scripts.evaluate_latex
```

Son komut 10 senaryoya kadar gerçek model isteği gönderir; token tüketir. Bir API hatası olursa yeni istekleri durdurur ve o ana kadarki sonuçları saklar. Zaman damgalı JSON sonuç dosyaları `data/evals/results/` altında oluşturulur. Tamamlanmayan, schema veya LaTeX doğrulama hatası veren istekler ayrı kaydedilir; API hatası dışındaki senaryolarda değerlendirme devam eder. Model yanıtlarını değerlendirme kriterleriyle manuel karşılaştırmak gerekir.

Reference Formatter, RAG ve web arayüzü henüz kullanıma açılmamıştır.

## 8. Example Input / Output

### Example 1 — LaTeX Converter (gerçek pilot çıktı, T02)

**Input:**

`I = ∫₀¹ x e^(-x²) dx`

**Output:**

```latex
\[
I = \int_{0}^{1} x e^{-x^{2}}\,\mathrm{d}x
\]
```

İntegral çözülmeden LaTeX biçimine dönüştürülmüştür. Bu örnek Aşama 6 gerçek pilot deneyinden alınmıştır; `warnings=[]`. T08 örneğinde atıf anahtarı verilmediğinde model yazar-yıl metnini korumuş ve `warnings=["Citation key was not provided."]` döndürmüştür. Uyarı, LaTeX metninden ayrı bir alandır.

### Example 2 — Reference Formatter (planlanan örnek)

**Input:**

- Author: Example, A.
- Year: 2026
- Title: Numerical methods for example problems
- Publication type: Book
- Publisher: Example Press
- Target output: BibTeX

**Expected Output:**

```bibtex
@book{example2026,
    author    = {Example, A.},
    title     = {Numerical methods for example problems},
    year      = {2026},
    publisher = {Example Press}
}
```

İkinci örnek kurgusaldır ve henüz uygulama tarafından üretilmemiştir.

### Pilot Evaluation Results

Manuel puanlama: her senaryoda içerik, LaTeX ve talimat kriterleri için 0/1; 10 senaryo için maksimum 30 puan.

| Metric | Initial prompt (v0.2.0) | Refined prompt (v0.2.0) | Structured output (v0.3.0) |
|---|---:|---:|---:|
| Completed requests | 10/10 | 10/10 | 10/10 |
| Manual score | 28/30 (%93,33) | 30/30 (%100) | 30/30 (%100) |
| All criteria passed | 8/10 | 10/10 | 10/10 |
| Schema validation errors | — | — | 0 |
| LaTeX structural validation errors | — | — | 0 |
| Total input tokens | 12.884 | 17.810 | 18.296 |
| Total output tokens | 1.914 | 2.170 | 2.232 |
| Total tokens | 14.798 | 19.980 | 20.528 |
| Mean elapsed time (s) | 0,709 | 2,305 | 1,448 |
| Median elapsed time (s) | 0,391 | 0,634 | 0,470 |

T06 ve T10 ilk deneyde birer puan kaybetmiş, iki prompt kuralı eklenerek hedefli tekrarda 6/6 ve tam tekrarda 30/30 elde edilmiştir. Aşama 6'da aynı veri seti ve model ayarlarıyla 10/10 teknik tamamlanma, sıfır tamamlanmamış yanıt, sıfır schema/LaTeX doğrulama ve API hatası, 30/30 onaylı manuel puan elde edilmiştir. Önceki iyileştirilmiş koşuya göre toplam token 548 (%2,74) arttı. Süre farkları tek koşu ve değişken API gecikmeleri nedeniyle nedensel performans kanıtı değildir.

Deney kayıtları:

- [İlk pilot koşu (24 Aralık 2026)](data/evals/results/llm_only_20261224T165913_673226Z.json)
- [T06/T10 hedefli tekrar](data/evals/results/llm_only_20261224T170620_702377Z.json)
- [İyileştirilmiş tam koşu](data/evals/results/llm_only_20261224T170923_874566Z.json)
- [Structured Output tam koşu (25 Aralık 2026)](data/evals/results/llm_only_20261225T124404_282890Z.json)

Önceki kayıtlar tarihsel karşılaştırma için değiştirilmez. Yeni kayıt ham JSON yanıtını, doğrulanmış içeriği, hata katmanını, schema ve doğrulama sürümünü, model ayarlarını, veri seti/prompt SHA-256 özetlerini, süre ve token bilgilerini saklar. Manuel puanlama mevcut üç kriterle korunmuştur. T08 uyarısının İngilizce olması ve bazı biçim tercihleri katı dil/tipografi değerlendirmesi olarak puanlanmamıştır. Aynı pilot girdiler prompt geliştirmesinde kullanıldığı için Aşama 15'te bağımsız nihai değerlendirme gerekir. TeX derleyicisi ile doğrulama yapılmamıştır.

## 9. Key Features

**Çalışan özellikler:**

- Akademik metin, denklem ve tablo gibi içeriklerden yapılandırılmış LaTeX parçası ve ayrı uyarı listesi üretimi.
- Beş few-shot örneği ve dinamik biçim tercihiyle dönüşüm.
- İçeriği ve mevcut LaTeX/atıfları korumaya yönelik prompt kuralları.
- YAML yapılandırması, çoklu mesaj destekli LLMClient ve modüler dönüşüm servisi.
- API hata yönetimi, yanıt tamamlanma kontrolü, token ve süre ölçümü.
- JSON Schema strict mode, Pydantic kontrolü, temel yapısal LaTeX doğrulaması ve katmanlı hata yönetimi.
- Dry-run ve gerçek pilot değerlendirme; 111 başarılı otomatik test.

**Planlanan özellikler:**

- Referans biçimlendirme ve BibTeX üretimi.
- Bilgi tabanı, metadata, embedding, vector store ve RAG.
- Gelişmiş LaTeX doğrulaması ve derleme kontrolü.
- LLM-only/RAG karşılaştırması ve basit web arayüzü.

## 10. Limitations

- Bu aşamada yalnızca LLM-only LaTeX Converter çalışmaktadır; RAG, Reference Formatter ve UI henüz uygulanmamıştır.
- JSON Schema ve temel LaTeX doğrulamasından geçmek akademik doğruluğu veya derlenebilirliği garanti etmez. Validator temel süslü parantez, açık matematik ayraçları ve ortam eşleşmelerini denetler; yorumlar ve literal içerikler dikkate alınır. Dollar ayraçları, makro/paket semantiği, derleme ve otomatik düzeltme bu aşamanın kapsamı dışındadır. Çıktılar kullanıcı tarafından incelenmelidir.
- Pilot 30/30, on senaryodaki manuel puanlamadır; bağımsız benchmark veya genel doğruluk oranı değildir. Model cevapları farklı çalıştırmalarda değişebilir.
- LaTeX ortamları gerekli paketleri/ortam tanımlarını gerektirebilir (ör. amsmath, amsthm, graphicx ve theorem/theorem* tanımı). Şekil dosyası veya bibliyografya dış kaynak olarak mevcut olmalıdır. Otomatik derleme kontrolü yapılmamıştır.
- Biçim tercihleri şimdilik servis düzeyinde metin olarak alınır; kontrollü arayüz seçenekleri ve kapsamlı güvenlik doğrulaması sonraki aşamalardır.
- API erişimi, maliyet, gecikme ve veri gizliliği dikkate alınmalıdır.
- Tüm dergi/referans stilleri veya büyük ölçekli benchmark hedeflenmemektedir. Math OCR ve fine-tuning MVP kapsamında değildir.

## 11. Future Improvements

- Daha fazla referans stilinin desteklenmesi.
- Daha geniş akademik doküman koleksiyonu.
- Math OCR entegrasyonu.
- Otomatik dergi kılavuzu işleme.
- Gelişmiş LaTeX doğrulama ve derleme sistemi.
- Daha kapsamlı evaluation veri seti.
- Yerel LLM modellerinin değerlendirilmesi.
- Gelişmiş kullanıcı arayüzü.

## 12. Project Status

**Status:** LLM-only LaTeX Converter with Structured Output and Validation

**Current Stage:** 6.7 — Version Checkpoint

**Last verified tag:** v0.2.0 (`dc5381f`)

**Target version:** v0.3.0 — Structured Output and Validation

**Development checkpoint:** `0f7bbd3` (pilot evaluation results)

**Target Final Version:** v1.0.0

Sürüm içeriği Aşama 6 geliştirmelerini kapsar. Sürüm numarası/lock, regression, commit ve etiket doğrulaması 6.7'nin kapanış adımlarıdır.

## 13. Repository Workflow

- Geliştirme student/ebutalib-celik branch'i
  üzerinde gerçekleştirilmektedir.
- main branch kontrollü olarak korunmaktadır.
- Doğrudan main branch üzerine geliştirme ve
  push işlemi yapılmayacaktır.
- Anlamlı geliştirme noktalarında commit
  oluşturulacaktır.
- Commitler düzenli olarak GitHub'a gönderilecektir.
- Önemli sürümler Git tag ile işaretlenecektir.
- Sürüm değişiklikleri CHANGELOG.md dosyasında
  kayıt altına alınacaktır.
- Python ortamı ve bağımlılıklar uv ile
  yönetilecektir.
- API anahtarları, yerel sanal ortam ve hassas
  veriler repository'ye eklenmeyecektir.

## 14. Author

- Name: Ebutalib Çelik
- Final Project Topic: RAG-based Academic LaTeX
  and Reference Assistant
