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
    F --> H[Groq API / GPT-OSS 120B]
    H --> I[LLMResponse]
    I --> J{Response complete?}
    J -->|Yes| K[Raw LaTeX and Metrics]
    J -->|No| L[LaTeXConversionError]
```

- `PromptBuilder`: YAML doğrulama, dinamik prompt şablonu ve beş few-shot örneğinden mesaj listesi hazırlama. Toplam 12 mesaj tek API isteğinde gönderilir.
- `LLMClient`: Ortam değişkenine dayalı anahtar yönetimi, model ayarları, mesaj doğrulama, API çağrısı ve hata yönetimi.
- `LLMResponse`: İçerik, model, token sayıları, geçen süre ve tamamlanma bilgisi.
- `LaTeXConverter`: Dependency Injection ile iş akışını yönetir ve tamamlanmayan yanıtı hata olarak bildirir.
- Evaluation: YAML pilot veri seti, JSON deney kaydı, manuel üç kriterli puanlama.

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

Bu ikinci şema hedef mimaridir; retrieval, Reference Formatter ve yapılandırılmış çıktı doğrulaması henüz tamamlanmamıştır. RAG'ın katkısı Aşama 15'te bağımsız senaryolar üzerine karşılaştırmalı olarak ölçülecektir.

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
| Structured Output | Pydantic | Proposed |
| UI / Interface | Streamlit | Proposed |

Başlangıç model ayarları `config/app.yaml` içinde: temperature 0.6, reasoning_effort medium, max_completion_tokens 2048, timeout_seconds 30.0. Gelecekteki bileşenler ilgili aşamalarda değerlendirilecektir.

## 5. Project Structure

### Current Folder Structure (v0.2.0 hazırlığı)

```text
latex-assistant/
├── app/
│   ├── __init__.py
│   ├── generation/
│   │   ├── __init__.py
│   │   ├── llm_client.py
│   │   └── prompt_builder.py
│   └── services/
│       ├── __init__.py
│       └── latex_converter.py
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
│   └── test_latex_converter.py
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

Ingestion, retrieval, validation, evaluation, bilgi tabanı veri klasörleri (raw/processed/chroma), kullanıcı arayüzü ve gerektiğinde docs/notebooks/retrieval.yaml ilgili aşamalarda eklenecektir.

### Folder Descriptions

- `app/`: Python kaynak kodları; generation ve services katmanları.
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

Geliştirme ortamında son doğrulanan sonuç 53 passed (20 LLMClient, 23 PromptBuilder, 10 LaTeXConverter).

Gerçek LaTeX dönüşümü (geçerli API anahtarı gerekir):

```powershell
uv run --locked python -c "from app.services.latex_converter import LaTeXConverter; result = LaTeXConverter().convert('I = ∫₀¹ x e^(-x²) dx'); print(result.content)"
```

Pilot veri setini API isteği olmadan doğrulamak:

```powershell
uv run --locked python -m scripts.evaluate_latex --dry-run
```

Gerçek model değerlendirmesini çalıştırmak:

```powershell
uv run --locked python -m scripts.evaluate_latex
```

Son komut 10 senaryoya kadar gerçek model isteği gönderir; token tüketir. Bir API hatası olursa yeni istekleri durdurur ve o ana kadarki sonuçları saklar. Zaman damgalı JSON sonuç dosyaları `data/evals/results/` altında oluşturulur. Model yanıtlarını değerlendirme kriterleriyle manuel karşılaştırmak gerekir.

Reference Formatter, RAG ve web arayüzü henüz kullanıma açılmamıştır.

## 8. Example Input / Output

### Example 1 — LaTeX Converter (gerçek pilot çıktı, T02)

**Input:**

`I = ∫₀¹ x e^(-x²) dx`

**Output:**

```latex
\[
I = \int_{0}^{1} x\,e^{-x^{2}}\,dx
\]
```

İntegral çözülmeden LaTeX biçimine dönüştürülmüştür. Bu örnek son 10 senaryolu gerçek deneyden alınmıştır.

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

| Metric | Initial prompt | Refined prompt |
|---|---:|---:|
| Completed requests | 10/10 | 10/10 |
| Manual score | 28/30 (%93,33) | 30/30 (%100) |
| All criteria passed | 8/10 | 10/10 |
| Total input tokens | 12.884 | 17.810 |
| Total output tokens | 1.914 | 2.170 |
| Total tokens | 14.798 | 19.980 |
| Mean elapsed time (s) | 0,709 | 2,305 |
| Median elapsed time (s) | 0,391 | 0,634 |

T06 (ek matematiksel ara adım) ve T10 (eksik açıklayıcı cümle) ilk deneyde birer puan kaybetmiştir. İki kural eklenerek prompt iyileştirilmiş ve hedefli T06/T10 tekrarı 6/6 puan almıştır. Son tam koşuda 30/30 elde edilmiştir. Tek koşu, küçük veri seti ve değişken API süreleri nedeniyle anlamlı istatistiksel üstünlük veya nedensel performans iddiası yapılmamaktadır.

Deney kayıtları (24 Aralık 2026):

- [İlk pilot koşu](data/evals/results/llm_only_20261224T165913_673226Z.json)
- [T06/T10 hedefli tekrar](data/evals/results/llm_only_20261224T170620_702377Z.json)
- [İyileştirilmiş tam koşu](data/evals/results/llm_only_20261224T170923_874566Z.json)

JSON kayıtları model ayarlarını, veri seti ve prompt özetlerini (SHA-256), girdileri, çıktıları, süreleri, token bilgilerini ve manuel kriter puanlarını saklar. Aynı pilot girdiler prompt iyileştirmesinde kullanılmıştır; Aşama 15 için bağımsız nihai değerlendirme gerekir. LaTeX derleyicisiyle doğrulama henüz yapılmamıştır.

## 9. Key Features

**Çalışan özellikler:**

- Akademik metin, denklem ve tablo gibi içeriklerden ham LaTeX parçası üretimi.
- Beş few-shot örneği ve dinamik biçim tercihiyle dönüşüm.
- İçeriği ve mevcut LaTeX/atıfları korumaya yönelik prompt kuralları.
- YAML yapılandırması, çoklu mesaj destekli LLMClient ve modüler dönüşüm servisi.
- API hata yönetimi, yanıt tamamlanma kontrolü, token ve süre ölçümü.
- Dry-run ve gerçek pilot değerlendirme; 53 başarılı otomatik test.

**Planlanan özellikler:**

- Referans biçimlendirme ve BibTeX üretimi.
- Bilgi tabanı, metadata, embedding, vector store ve RAG.
- Structured output ve LaTeX sözdizimi/derleme doğrulaması.
- LLM-only/RAG karşılaştırması ve basit web arayüzü.

## 10. Limitations

- Bu aşamada yalnızca LLM-only LaTeX Converter çalışmaktadır; RAG, Reference Formatter, structured output ve UI henüz uygulanmamıştır.
- LLM yanıtının tamamlanması, akademik doğruluk veya derlenebilirliği garanti etmez. Çıktılar kullanıcı tarafından incelenmelidir.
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

**Status:** LLM-only LaTeX Converter implemented

**Current Stage:** 5.6 — Version Checkpoint

**Version:** v0.2.0

**Target Final Version:** v1.0.0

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
