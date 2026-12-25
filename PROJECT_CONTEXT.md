# Project Context

## 1. Project Title

LaTeX Assistant: RAG Tabanlı Akademik LaTeX
ve Referans Asistanı

## 2. Project Goal

Bu projenin temel amacı, akademik metinlerin,
matematiksel ifadelerin ve atıfların LaTeX biçimine
dönüştürülmesini ve bibliyografik kaynakların hedef
referans kurallarına göre düzenlenmesini sağlayan
RAG tabanlı bir yapay zekâ uygulaması geliştirmektir.

Proje, açıklanabilir, modüler, tekrar üretilebilir
ve L3 seviyesinde çalışan bir MVP oluşturmayı
hedeflemektedir.

## 3. Business / Use Case Context

Proje, akademik araştırma, bilimsel yayın hazırlama
ve akademik doküman işleme alanlarında kullanılmak
üzere geliştirilmektedir.

Uygulamanın akademik içerik hazırlama, LaTeX
dönüşümü ve farklı dergilerin referans kurallarına
uyum sağlama süreçlerini kolaylaştırması
hedeflenmektedir.

## 4. Problem Statement

Akademik metinlerin LaTeX biçimine dönüştürülmesi,
matematiksel ifadelerin doğru kodlanması ve
kaynakçaların farklı yayıncıların kurallarına göre
düzenlenmesi zaman alan işlemlerdir.

Genel amaçlı büyük dil modelleri bu işlemleri
gerçekleştirebilmekle birlikte hatalı LaTeX kodları,
eksik veya uydurulmuş bibliyografik bilgiler ve
dergi kurallarına uygun olmayan çıktılar üretebilir.

Bu problemin azaltılması amacıyla güvenilir
dokümanlardan ilgili kuralları getiren ve dil
modeline bağlam sağlayan bir RAG sistemi
geliştirilecektir.

## 5. Target User

- Akademisyenler
- Araştırmacılar
- Lisansüstü öğrenciler
- LaTeX kullanan üniversite öğrencileri
- Bilimsel yayın hazırlayan kullanıcılar

## 6. Target Workflow

Sistem iki temel iş akışına sahip olacaktır.

### Document Ingestion Workflow

Document Source
→ Parsing
→ Preprocessing
→ Metadata Extraction
→ Chunking
→ Embedding
→ Vector Store

### User Request Workflow

User Input
→ Request Processing
→ Retrieval
→ Prompt Construction
→ LLM Generation
→ Output Validation
→ Final Output

Basit dönüşümlerde doğrudan LLM kullanımı desteklenir ve ileride RAG tabanlı yöntemle karşılaştırılacaktır.

### Implemented LLM-only Workflow (v0.3.0 sürüm hazırlığı)

User Input → LaTeXConverter → PromptBuilder (YAML kuralları + 5 yapılandırılmış few-shot çift + gerçek kullanıcı mesajı) → LLMClient.generate(messages, response_model=LaTeXOutput) → Groq / GPT-OSS 120B (JSON Schema strict mode) → LLMResponse → tamamlanma kontrolü → Pydantic JSON doğrulaması → temel LaTeX yapısal doğrulaması → LaTeXConversionResult (output + response).

Aşama 4–5 LLM-only altyapısını oluşturmuş, Aşama 6 iki katmanlı doğrulamayı eklemiş ve gerçek API ile sınamıştır. Uyarılar LaTeX'ten ayrıdır. Tamamlanmama, schema hatası ve yapısal hata ayrı ele alınır; otomatik düzeltme/yeniden deneme yapılmaz. Retrieval, Reference Formatter ve kullanıcı arayüzü henüz uygulanmamıştır.

## 7. In Scope

### LaTeX Converter

- Akademik metinlerin LaTeX biçimine dönüştürülmesi.
- Matematiksel ifadelerin LaTeX kodlarının üretilmesi.
- Denklem, tablo, teorem ve benzeri akademik
  yapıların oluşturulması.
- Mevcut akademik içeriğin ve atıfların korunması.

### Reference Formatter

- Bibliyografik kaynak bilgilerinin düzenlenmesi.
- Seçilen standart referans stillerinin uygulanması.
- İndekslenen dergi ve yayıncı kılavuzlarının
  kullanılması.
- Uygun BibTeX kayıtlarının oluşturulması.
- Eksik kaynak bilgilerinin tespit edilmesi.

### Common Infrastructure

- Doküman işleme ve RAG altyapısının geliştirilmesi.
- Metadata destekli doküman arama.
- LLM API entegrasyonu.
- Prompt yönetimi ve çıktı doğrulama.
- LLM-only ve RAG tabanlı yöntemlerin karşılaştırılması.
- Basit kullanıcı arayüzü.
- Test, dokümantasyon ve GitHub sürüm yönetimi.

## 8. Out of Scope

- Fine-tuning ve sıfırdan model eğitimi.
- Math OCR ve görüntüden denklem çıkarma.
- Tam kapsamlı LaTeX editörü.
- Otomatik akademik makale yazımı.
- Genel amaçlı akademik araştırma asistanı.
- Tüm dergi ve yayıncı stillerinin desteklenmesi.
- Production seviyesinde uygulama geliştirme.
- Büyük ölçekli benchmark çalışmaları.

## 9. Input Types

### Knowledge Base Inputs

- LaTeX dokümantasyonu ve kullanım örnekleri.
- BibTeX dokümantasyonu.
- Standart referans stili kılavuzları.
- Dergi ve yayıncıların referans kuralları.
- PDF, TXT ve Markdown formatındaki uygun belgeler.

### User Inputs

- Düz metin biçimindeki akademik içerikler.
- Metinsel matematiksel ifadeler.
- Bibliyografik kaynak bilgileri.
- Mevcut kaynakça kayıtları.
- Hedef referans stili veya dergi bilgisi.

Kesin bilgi tabanı dokümanları ve desteklenen
referans stilleri ilgili geliştirme aşamalarında
belirlenecektir.

## 10. Expected Output

- LaTeX kodu ve uygun .tex çıktıları.
- Matematiksel ifadelerin LaTeX gösterimleri.
- Hedef stile göre biçimlendirilmiş kaynakçalar.
- BibTeX kayıtları ve uygun .bib çıktıları.
- Eksik bibliyografik bilgilere ilişkin uyarılar.
- RAG kullanıldığında getirilen kaynak kurallarına
  ilişkin bilgiler.
- Çıktı doğrulama sonuçları.

## 11. Technical Direction

### Planned Components

- Document Loader
- Parser / Preprocessing
- Metadata Extraction
- Chunking
- Embedding Model
- Vector Store
- Retriever
- Prompt Template
- LLM Client
- Output Validation
- Evaluation
- User Interface

### Confirmed Technical Choices

- Language: Python 3.12
- Development Environment: Windows / VS Code
- Environment and Dependency Management: uv
- Project Configuration: TOML
- Application Configuration: YAML
- Version Control: Git
- Repository Hosting: GitHub
- Repository Visibility: Public
- Architecture: Modular Architecture
- Development Strategy: Incremental Development
- LLM Integration: API-based
- LLM Provider: Groq
- LLM Model: GPT-OSS 120B (`openai/gpt-oss-120b`)
- LLM SDK: groq
- API Key Management: python-dotenv / `GROQ_API_KEY`
- YAML Parsing: PyYAML
- Testing: pytest / unittest.mock
- Prompt Management: YAML, Türkçe system prompt, dinamik user prompt, ayrı user/assistant few-shot mesajları
- LLM Interface: `generate(messages, response_model=...)`; isteğe bağlı schema; LLMResponse
- Application Service: LaTeXConverter / Dependency Injection / LaTeXConversionResult
- Structured Output: Pydantic 2.14.4, JSON Schema, Groq strict mode; `latex` ve `warnings` zorunlu
- Output Validation: Pydantic katı tip ve alan kontrolü, LaTeXValidator temel yapısal kontrolü
- Pilot Evaluation: JSON sonuçları, manuel üç kriterli puanlama, zaman ve token ölçümü

### Proposed Technical Choices

- RAG Framework: LangChain veya uygun alternatif
- PDF Parser: PyMuPDF
- Embedding: Sentence Transformers
- Vector Store: ChromaDB
- User Interface: Streamlit

Önerilen teknolojiler ilgili öğrenme aşamalarında
değerlendirilecek ve kesin kararlar DECISIONS.md
dosyasına kaydedilecektir.

LLM sağlayıcısı ve model kesinleşmiştir. Embedding modeli, RAG framework, parser, vektör deposu ve kullanıcı arayüzü henüz kesinleşmemiştir.

## 12. Constraints

- Proje için belirlenen toplam süre 45 gündür.
- Hedef, L3 seviyesinde çalışan bir MVP'dir.
- Geliştirme yerel bilgisayarda gerçekleştirilecektir.
- Güçlü bir GPU kullanımı zorunlu olmayacaktır.
- API kullanım maliyetleri kontrol altında tutulacaktır.
- Bilgi tabanı başlangıçta sınırlı tutulacaktır.
- Doküman kullanım ve paylaşım izinlerine uyulacaktır.
- API anahtarları ve hassas veriler GitHub
  repository'sine yüklenmeyecektir.
- Python bağımlılıkları uv ile yönetilecektir.
- Tüm geliştirmeler öğrenci branch'inde yürütülecektir.

## 13. Assumptions

- Kullanıcıların akademik metinleri veya kaynak
  bilgilerini sisteme sağlayabildiği varsayılmaktadır.
- Kullanılan bilgi tabanı dokümanlarının güvenilir
  ve ilgili kuralları içeren kaynaklardan
  seçilmesi hedeflenmektedir.
- LLM API hizmetine erişim sağlanabileceği
  varsayılmaktadır.
- Başlangıç doküman koleksiyonunun yerel CPU
  kaynaklarıyla işlenebilecek büyüklükte olması
  beklenmektedir.
- Yeni dergi kılavuzlarının model yeniden
  eğitilmeden indekslenebilmesi hedeflenmektedir.

## 14. Risks

| Risk | Mitigation Strategy |
|---|---|
| Hatalı retrieval | Chunking, top-k ve metadata filtrelerinin değerlendirilmesi. |
| Hallucination | Dönüşüm kuralları ve few-shot örnekleri uygulanır; yapılandırılmış doğrulama eklendi; RAG bağlamı sonraki aşamalarda eklenecektir. Şema doğruluğu içerik doğruluğunun garantisi değildir. |
| Hatalı LaTeX kodu | Temel yapısal doğrulama uygulandı; uygun örneklerde derleme kontrolü planlıdır. |
| Eksik kaynak bilgileri | Eksik alanların tespiti ve kullanıcıya bildirilmesi. |
| PDF parsing hataları | Metin çıkarma sonuçlarının kontrol edilmesi. |
| API maliyeti | Sınırlı testler ve kontrollü token kullanımı. |
| API erişim sorunları | Hata yönetimi ve yapılandırılabilir LLM istemcisi. |
| Veri gizliliği | Gizli bilgilerin ve izinsiz belgelerin paylaşılmaması. |
| Bağımlılık uyumsuzluğu | uv, uv.lock ve aşamalı entegrasyon testleri. |
| Kapsamın büyümesi | Kilitlenmiş MVP kapsamının korunması. |

## 15. Success Criteria

Projenin başarılı sayılması için aşağıdaki temel
kriterlerin karşılanması hedeflenmektedir:

- İki temel kullanım senaryosunun çalışması.
- Uçtan uca çalışan bir RAG zincirinin oluşturulması.
- İlgili akademik kuralların bilgi tabanından
  getirilebilmesi.
- Kullanılabilir LaTeX ve referans çıktılarının
  üretilebilmesi.
- Eksik bibliyografik bilgilerin uydurulmaması
  için gerekli kontrollerin uygulanması.
- LLM-only ve RAG + LLM yöntemlerinin aynı test
  girdileri üzerinde karşılaştırılması.
- Kurulum ve çalıştırma işlemlerinin tekrar
  üretilebilir olması.
- Modüler ve açıklanabilir Python kodlarının
  geliştirilmesi.
- GitHub üzerinde anlamlı geliştirme geçmişinin
  oluşturulması.
- İstenen proje dokümantasyonunun tamamlanması.
- Projenin 3-5 dakikalık bir demo ile sunulabilmesi.

Başlangıç değerlendirme planı, 10 LaTeX ve
10 referans senaryosundan oluşan toplam 20
test girdisinin iki yöntemle karşılaştırılmasıdır.

Kesin bağımsız test sayısı ve değerlendirme ölçütleri Aşama 15'te belirlenecektir.

### Current evidence (Aşama 4–6)

- Ön model değerlendirmesi: 10/12; Groq / GPT-OSS 120B seçildi.
- 53 otomatik test başarılı: 20 LLMClient, 23 PromptBuilder, 10 LaTeXConverter.
- Pilot değerlendirme: 10 senaryoda 28/30; iki prompt kuralı sonrası T06/T10 6/6 ve tüm senaryolar 30/30. Teknik tamamlanma her iki tam koşuda 10/10.
- İlk/tam tekrar toplam token: 14.798 / 19.980; ortalama istek süresi: 0,709 / 2,305 sn. Tek koşu ve küçük pilot veri seti nedeniyle bu farklar nedensel performans sonucu değildir.
- Aşama 5 pilotunda manuel içerik, LaTeX ve talimat kontrolü yapılmıştır. 30/30 puan derlenebilirlik, genel model başarısı veya RAG başarısı anlamına gelmez.
- Aynı pilot girdiler prompt iyileştirmesinde kullanıldığı için nihai karşılaştırmada bağımsız girdiler kullanılmalıdır.

### Structured Output evidence (Aşama 6)

- Pydantic 2.14.4 ile katı tip, zorunlu alan, ek alan yasağı ve JSON Schema deneyleri doğrulandı.
- 111/111 otomatik test başarılı (önceki 53 test).
- İki gerçek smoke test: integral dönüşümü ve eksik atıf anahtarı uyarısı.
- 25 Aralık 2026 pilotu: 10 planlanan, 10 denenen, 10 tamamlanan; tamamlanmamış, schema/LaTeX doğrulama, API hatası ve çalıştırılmamış senaryo sayısı 0.
- Aynı manuel kriterler ile 30/30 puan onaylandı. Toplam 20.528 token; ortalama 1,448 sn, medyan 0,470 sn. Önceki iyileştirilmiş koşu 19.980 token; tek koşudan genellenebilir hız sonucu çıkarılamaz.
- Veri seti ve model ayarları aynı, prompt özeti farklıdır. Yeni deney: `data/evals/results/llm_only_20261225T124404_282890Z.json`.
- Temel LaTeXValidator derleyici değildir; dollar ayraçları, makrolar, paketler ve akademik doğruluk tam kapsamda denetlenmez. Bağımsız değerlendirme ve uygun örneklerde derleme kontrolü planlanmaktadır.

## 16. Notes

Proje önerisi öğretim elemanı tarafından
onaylanmıştır.

Proje, 18 aşamalı öğrenme ve geliştirme yol
haritası doğrultusunda yürütülecektir.

Repository:
https://github.com/ebutalipcelik37/latex-assistant

Development Branch:
student/ebutalib-celik

Geliştirme doğrudan main branch üzerinde
yapılmayacaktır.

Her önemli geliştirme aşaması anlamlı commitler
ile kayıt altına alınacak, uygun kilometre
taşlarında sürüm numarası güncellenecektir.

İlk sürüm: v0.1.0 (etiket doğrulandı).
Son doğrulanan etiket: v0.2.0 (`dc5381f`).
Hedef sürüm: v0.3.0 — Structured Output and Validation.
Son doğrulanan geliştirme commit'i: `0f7bbd3` (yerel ve origin öğrenci branch'i).

Aşama 1–5 ve 6.1–6.6 tamamlandı. Aşama 6.7, beş belgenin toplu güncellenmesi ve v0.3.0 sürüm kontrolü, commit ve etiket işlemlerini kapsar. RAG altyapısına Aşama 7'de başlanacak, RAG zinciri Aşama 13'te birleştirilecektir.
