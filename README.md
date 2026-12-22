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

Proje, güvenilir akademik dokümanlardan ilgili
kuralların getirilmesi ve büyük dil modeline bağlam
olarak verilmesi yaklaşımına dayanmaktadır.

Planlanan RAG pipeline aşağıdaki bileşenlerden
oluşmaktadır:

1. Document ingestion
2. Parsing and preprocessing
3. Metadata extraction
4. Chunking
5. Embedding
6. Vector store
7. Retrieval
8. Prompt construction
9. LLM response generation
10. Output validation

### Architecture Summary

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

İki temel kullanım senaryosu ortak RAG ve LLM
altyapısından yararlanacaktır.

Basit dönüşümlerde doğrudan LLM kullanımı da
desteklenecektir.

LLM-only ve RAG + LLM yöntemleri karşılaştırmalı
olarak değerlendirilecektir.

Bu şema projenin hedef mimarisini göstermektedir.
Bileşenlerin implementasyonu geliştirme sürecinde
aşamalı olarak gerçekleştirilecektir.

## 4. Tech Stack

| Component | Choice | Status |
|---|---|---|
| Language | Python 3.12 | Confirmed |
| Development Environment | Windows / VS Code | Confirmed |
| Dependency Management | uv | Confirmed |
| Project Configuration | TOML | Confirmed |
| Application Configuration | YAML | Confirmed |
| Version Control | Git / GitHub | Confirmed |
| LLM Integration | API-based | Confirmed |
| RAG Framework | LangChain or alternative | Proposed |
| Document Parser | PyMuPDF | Proposed |
| Embedding | Sentence Transformers | Proposed |
| Vector DB | ChromaDB | Proposed |
| Structured Output | Pydantic | Proposed |
| Testing | pytest | Proposed |
| UI / Interface | Streamlit | Proposed |
| Evaluation | LLM-only vs. RAG + LLM | Planned |
| LLM Provider | Groq |	Confirmed |
| LLM Model |	GPT-OSS 120B |	Confirmed |

LLM sağlayıcısı, model, embedding modeli ve
diğer teknik seçenekler ilgili geliştirme
aşamalarında kesinleştirilecektir.

## 5. Project Structure

### Planned Folder Structure

```text
latex-assistant/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── ui.py
│   ├── ingestion/
│   ├── retrieval/
│   ├── generation/
│   ├── services/
│   ├── validation/
│   └── evaluation/
├── config/
│   ├── app.yaml
│   ├── retrieval.yaml
│   └── prompts.yaml
├── data/
│   ├── raw/
│   ├── processed/
│   ├── chroma/
│   └── evals/
├── docs/
│   ├── architecture/
│   └── examples/
├── notebooks/
├── tests/
├── README.md
├── PROJECT_CONTEXT.md
├── TASKS.md
├── DECISIONS.md
├── CHANGELOG.md
├── pyproject.toml
├── uv.lock
├── .python-version
├── .env.example
└── .gitignore
```

Bu klasör yapısı hedef mimariyi göstermektedir.
Dosyalar ve modüller ihtiyaç duyuldukça
oluşturulacaktır.

### Folder Descriptions

- `app/`: Uygulamanın Python kaynak kodları.
- `config/`: Model, retrieval ve prompt ayarları.
- `data/`: Dokümanlar, işlenmiş veriler ve
  değerlendirme veri setleri.
- `docs/`: Mimari açıklamalar ve kullanım örnekleri.
- `notebooks/`: Küçük deneyler ve prototip çalışmaları.
- `tests/`: Otomatik yazılım testleri.

### Project Documentation

- `PROJECT_CONTEXT.md`: Proje kapsamı, hedefler,
  varsayımlar ve riskler.
- `DECISIONS.md`: Teknik ve mimari kararlar.
- `TASKS.md`: Görev ve geliştirme takibi.
- `CHANGELOG.md`: Önemli sürüm değişiklikleri.
- `README.md`: Proje tanıtımı ve kullanım rehberi.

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

LLM entegrasyonunda gerekli API anahtarları,
yerel ortam değişkenleri üzerinden yönetilecektir.

Sağlayıcıya özgü değişkenler LLM sağlayıcısı
belirlendikten sonra `.env.example` dosyasında
tanımlanacaktır.

Gerçek API anahtarlarını içeren `.env` dosyası
GitHub repository'sine eklenmeyecektir.

## 7. Run Instructions

Proje şu anda başlangıç geliştirme aşamasındadır.

Mevcut çalışma ortamını doğrulamak için:

```bash
uv run --locked python --version
```

Beklenen Python sürümü:

```text
Python 3.12.x
```

LaTeX Converter, Reference Formatter, RAG pipeline
ve kullanıcı arayüzünün çalıştırma komutları
ilgili modüller geliştirildikten sonra buraya
eklenecektir.

## 8. Example Input / Output

Aşağıdaki örnekler projenin hedeflenen davranışını
göstermektedir. Henüz uygulama tarafından
üretilmiş test sonuçları değildir.

### Example 1 — LaTeX Converter

**Input:**

Bir fonksiyonun ikinci türevi f''(x) = 2x + 3
olarak verilmiştir.

**Expected Output:**

```latex
Bir fonksiyonun ikinci türevi
\begin{equation}
    f''(x) = 2x + 3
\end{equation}
olarak verilmiştir.
```

### Example 2 — Reference Formatter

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

İkinci örnek, yalnızca çıktı formatını göstermek
amacıyla hazırlanmış kurgusal bir bibliyografik
kayıttır.

Gerçek uygulama çıktıları geliştirme ve
değerlendirme aşamalarında eklenecektir.

## 9. Key Features

Planlanan temel özellikler:

- Akademik metinden LaTeX kodu üretimi.
- Matematiksel ifadelerin LaTeX'e dönüştürülmesi.
- Akademik içeriğin ve mevcut atıfların korunması.
- Standart referans stillerine göre biçimlendirme.
- İndekslenmiş dergi kılavuzlarının kullanılması.
- BibTeX kayıtlarının oluşturulması.
- Eksik bibliyografik bilgilerin bildirilmesi.
- RAG destekli çıktı üretimi.
- Metadata destekli retrieval.
- LaTeX ve referans çıktı doğrulaması.
- LLM-only ve RAG tabanlı yöntemlerin karşılaştırılması.
- Basit kullanıcı arayüzü.

## 10. Limitations

- Proje başlangıçta sınırlı bir doküman
  koleksiyonuyla geliştirilecektir.
- Tüm dergi ve yayıncı referans stillerinin
  desteklenmesi hedeflenmemektedir.
- LLM çıktılarının akademik doğruluğu her
  durumda garanti edilemez.
- Üretilen LaTeX ve bibliyografik çıktılar
  kullanıcı tarafından kontrol edilmelidir.
- API erişimi, maliyet ve internet bağlantısı
  sistem kullanımını etkileyebilir.
- Görüntüden matematiksel ifade çıkarma
  MVP kapsamında değildir.
- Proje henüz başlangıç geliştirme aşamasındadır.

Gerçek test ve değerlendirme sonuçlarına göre
bu bölüm güncellenecektir.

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

**Status:** LLM and API Integration

**Current Stage:** Project Foundation and Documentation

**Version:** v0.1.0

**Target Final Version:** v1.0.0

Proje, öğretim elemanı tarafından onaylanmış
18 aşamalı öğrenme ve geliştirme planına uygun
şekilde geliştirilmektedir.

Başlangıç ortamı kurulmuş ve doğrulanmıştır.

Henüz LaTeX Converter, Reference Formatter ve
RAG pipeline implementasyonu tamamlanmamıştır.

Güncel görevler TASKS.md, teknik kararlar
DECISIONS.md ve sürüm değişiklikleri CHANGELOG.md
dosyaları üzerinden takip edilecektir.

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