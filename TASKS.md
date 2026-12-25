# Tasks

Bu belge, LaTeX Assistant projesindeki görevlerin,
öğrenme aşamalarının, geliştirme ilerlemesinin ve
kilometre taşlarının takip edilmesi için kullanılmaktadır.

Görevler gerçek geliştirme durumuna göre düzenli
olarak güncellenecektir.

## Project Status

- Current Phase: Core Implementation
- Current Stage: 6.7 — Documentation and Version Preparation
- Current Focus: Aşama 6 dokümantasyonu ve v0.3.0 sürüm doğrulaması
- Last verified tag: v0.2.0 (`dc5381f`)
- Target Version: v0.3.0
- Last Updated: 2026-12-25
- Last verified development commit: `0f7bbd3` (structured output pilot evaluation)

Repository: https://github.com/ebutalipcelik37/latex-assistant

Development Branch: `student/ebutalib-celik`

Aşama 1–5 ve 6.1–6.6 tamamlandı. Aşama 6.7 kapsamında sürüm commit'i ve v0.3.0 etiketinin oluşturulması/doğrulanması beklemektedir.

---

## Backlog

- [ ] Bilgi tabanı dokümanlarını belirlemek.
- [ ] Ingestion ve preprocessing geliştirmek.
- [ ] Chunking stratejisini uygulamak.
- [ ] Embedding ve vector store oluşturmak.
- [ ] Retrieval altyapısını geliştirmek.
- [ ] Tam RAG zincirini oluşturmak.
- [ ] Reference Formatter modülünü tamamlamak.
- [ ] Bağımsız test girdileriyle LLM-only ve RAG karşılaştırmasını yapmak.
- [ ] Kullanıcı arayüzünü geliştirmek.
- [ ] Final testlerini ve sunumu hazırlamak.

## In Progress

- [X] Aşama 6.7: Beş güncellenmiş belgeyi yerel projeye aktarmak.
- [X] `.env.example` dosyasını ve gizli bilgi içermediğini doğrulamak.
- [X] Proje sürümünü ve uv.lock dosyasını v0.3.0 ile uyumlu hale getirmek.
- [X] Son regression testleri, dry-run, sürüm commit'i, push, tag ve tag doğrulaması.

## Blocked

Şu anda geliştirme sürecini durduran herhangi bir
bilinen engel bulunmamaktadır.

## Done

- [x] Proje konusunun belirlenmesi.
- [x] Öğretim elemanının proje onayının alınması.
- [x] İki modüllü MVP kapsamının kesinleştirilmesi.
- [x] RAG yaklaşımının belirlenmesi.
- [x] 18 aşamalı öğrenme yol haritasının hazırlanması.
- [x] Yerel geliştirme ortamının seçilmesi.
- [x] Git ve GitHub temel kavramlarının öğrenilmesi.
- [x] Git kurulumu ve kullanıcı yapılandırması.
- [x] GitHub hesabının oluşturulması.
- [x] Public GitHub repository oluşturulması.
- [x] Repository bağlantısının öğretim elemanına iletilmesi.
- [x] Repository'nin yerel bilgisayara klonlanması.
- [x] Öğrenci branch'inin oluşturulması.
- [x] Öğrenci branch'inin GitHub'a gönderilmesi.
- [x] Yerel ve uzak branch bağlantısının doğrulanması.
- [x] OneDrive dışındaki yerel proje konumuna geçilmesi.
- [x] VS Code ve Git entegrasyonunun doğrulanması.
- [x] Modüler klasör yapısının planlanması.
- [x] uv kurulumunun doğrulanması.
- [x] Python 3.12.16 kurulumu.
- [x] uv projesinin başlatılması.
- [x] pyproject.toml dosyasının yapılandırılması.
- [x] .python-version dosyasının oluşturulması.
- [x] .gitignore dosyasının hazırlanması.
- [x] uv.lock ve yerel sanal ortamın oluşturulması.
- [x] Python çalışma ortamının doğrulanması.
- [x] PROJECT_CONTEXT.md başlangıç sürümünün hazırlanması.
- [x] DECISIONS.md başlangıç sürümünün hazırlanması.
- [x] Teknik proje altyapısının ilk commit'inin oluşturulması.
- [x] Başlangıç dokümantasyon commit'inin oluşturulması.
- [x] İlk proje commit'lerinin GitHub'a gönderilmesi.
- [x] README.md ve CHANGELOG.md başlangıç sürümlerini oluşturmak.
- [x] v0.1.0 temel sürümünü etiketlemek ve GitHub'a göndermek.
- [x] LLM sağlayıcısını ve modelini belirlemek (Groq / GPT-OSS 120B; ön değerlendirme 10/12).
- [x] YAML yapılandırmalı LLMClient ve LLMResponse geliştirmek.
- [x] Ortam değişkeninden API anahtarı okumak ve API hata yönetimini sağlamak.
- [x] LLMClient için başlangıçta 11 otomatik test çalıştırmak.
- [x] Dönüşüm kurallarını, system/user promptlarını ve beş few-shot örneğini tasarlamak.
- [x] config/prompts.yaml ve PromptBuilder geliştirmek (23 test; toplam 34 test).
- [x] generate(messages) metoduna geçmek ve LLMClient testlerini uyarlamak (20 test; toplam 43 test).
- [x] Dependency Injection ile LaTeXConverter servisini geliştirmek (10 servis testi).
- [x] İlk gerçek uçtan uca LaTeX dönüşümünü doğrulamak.
- [x] 10 senaryolu pilot veri seti ve evaluation betiğini geliştirmek.
- [x] İlk gerçek değerlendirmeyi gerçekleştirmek (28/30).
- [x] Promptu iki kural ile iyileştirmek ve T06/T10'u tekrar test etmek (6/6).
- [x] On senaryoyu tekrar değerlendirmek (30/30; manuel puanlama).
- [x] 53/53 otomatik regression testini doğrulamak.
- [x] Üç ham deney sonucunu ve ilgili geliştirmeleri GitHub'a göndermek (`891ebc6`).
- [x] v0.2.0 sürümünü hazırlamak ve etiketlemek (`dc5381f`).
- [x] Pydantic ve JSON Schema strict mode altyapısını öğrenmek.
- [x] LaTeXOutput modelini ve testlerini geliştirmek (`446d533`).
- [x] Yapılandırılmış çıktı akışını LLMClient, PromptBuilder, LaTeXConverter ve evaluation betiğine entegre etmek (`5909172`).
- [x] Temel LaTeX yapısal doğrulamasını ve hata raporlamasını geliştirmek (`24a513b`).
- [x] 111/111 otomatik test, iki gerçek smoke test ve 10 senaryolu gerçek pilot (30/30; sıfır doğrulama/API hatası).
- [x] Yapılandırılmış pilot değerlendirme sonucunu puanlamak ve GitHub'a göndermek (`0f7bbd3`).
---

## Phase 1 — Problem Definition and Scope

- [x] Problem tanımını oluşturmak.
- [x] Hedef kullanıcıları belirlemek.
- [x] Kullanım senaryolarını belirlemek.
- [x] Kapsam içi ve kapsam dışı özellikleri belirlemek.
- [x] Başarı kriterlerinin başlangıç tanımını yapmak.
- [x] Öğretim elemanından proje onayı almak.
- [x] GitHub repository ve öğrenci branch'i oluşturmak.
- [x] Geliştirme ortamını hazırlamak.
- [x] Proje mimarisini planlamak.
- [x] Başlangıç proje dokümantasyonunu tamamlamak.
- [x] v0.1.0 temel proje sürümünü oluşturmak.

## Phase 2 — Data and Documents

- [ ] Güvenilir LaTeX dokümantasyonlarını belirlemek.
- [ ] BibTeX dokümantasyonlarını belirlemek.
- [ ] Desteklenecek referans stillerini seçmek.
- [ ] Dergi ve yayıncı referans kılavuzlarını belirlemek.
- [ ] Dokümanların kullanım ve paylaşım izinlerini incelemek.
- [x] İlk 10 LaTeX pilot test girdisini hazırlamak.
- [ ] Nihai karşılaştırma için bağımsız LaTeX ve referans girdileri hazırlamak.
- [ ] Doküman biçimlerini incelemek.
- [ ] Parsing ve preprocessing yaklaşımını belirlemek.
- [ ] Metadata alanlarını tanımlamak.

## Phase 3 — RAG Design

- [ ] RAG framework seçimini yapmak.
- [ ] Chunking stratejisini belirlemek.
- [ ] Chunk size ve overlap değerlerini değerlendirmek.
- [ ] Embedding modelini seçmek.
- [ ] Vector store seçimini gerçekleştirmek.
- [ ] Retrieval yaklaşımını belirlemek.
- [ ] Metadata filtreleme stratejisini belirlemek.
- [ ] Top-k parametresini değerlendirmek.
- [x] LLM-only LaTeX prompt şablonlarını tasarlamak.
- [ ] RAG bağlamı ve Reference Formatter için prompt şablonlarını tasarlamak.
- [ ] Context construction yaklaşımını belirlemek.

## Phase 4 — Core Implementation

- [x] LLM API sağlayıcısını ve modeli seçmek.
- [x] Ortam değişkeni ve hata yönetimi kullanan LLM API istemcisi geliştirmek.
- [x] İlk LaTeX dönüşüm promptunu hazırlamak.
- [x] LLM-only LaTeX Converter geliştirmek.
- [x] Structured output altyapısı oluşturmak.
- [ ] Doküman yükleme modülünü geliştirmek.
- [ ] Parsing ve preprocessing modülünü geliştirmek.
- [ ] Chunking pipeline oluşturmak.
- [ ] Embedding pipeline oluşturmak.
- [ ] Vector store entegrasyonu gerçekleştirmek.
- [ ] Retriever modülünü geliştirmek.
- [ ] Retrieval ve LLM generation entegrasyonu yapmak.
- [ ] RAG tabanlı LaTeX Converter geliştirmek.
- [ ] Reference Formatter modülünü geliştirmek.
- [ ] BibTeX üretimini gerçekleştirmek.
- [x] LaTeX Converter için schema ve temel yapısal doğrulama geliştirmek.
- [ ] Reference Formatter doğrulamasını ve uygun örneklerde derleme kontrollerini geliştirmek.
- [ ] Basit kullanıcı arayüzünü oluşturmak.
- [ ] LaTeX ve BibTeX çıktılarını indirme özelliği eklemek.

## Phase 5 — Testing and Improvement

- [x] LaTeX Converter pilot evaluation veri setini hazırlamak.
- [ ] Nihai bağımsız evaluation veri setini hazırlamak.
- [x] Pilot testlerin beklenen sonuçlarını ve üç değerlendirme kriterini belirlemek.
- [ ] Nihai karşılaştırmanın kriterlerini ve test kapsamını kesinleştirmek.
- [x] LLMClient, PromptBuilder ve LaTeXConverter için unit testleri oluşturmak.
- [x] LaTeXOutput, LaTeXValidator ve evaluation testlerini oluşturmak; regression toplamı 111.
- [ ] Sonraki modüllerin unit testlerini oluşturmak.
- [x] LLM-only servis entegrasyon testlerini gerçekleştirmek.
- [ ] RAG ve referans bileşenlerinin entegrasyon testlerini gerçekleştirmek.
- [ ] Retrieval doğruluğunu değerlendirmek.
- [x] LaTeX çıktı doğruluğunu 10 senaryolu pilot testte manuel değerlendirmek.
- [ ] Bağımsız senaryolarla ve derleme kontrolüyle LaTeX değerlendirmesini genişletmek.
- [ ] Referans biçimlendirme doğruluğunu değerlendirmek.
- [ ] Bibliyografik bilgilerin korunmasını kontrol etmek.
- [ ] Uygun örneklerde LaTeX derlenebilirliğini
  kontrol etmek.
- [ ] LLM-only ve RAG + LLM yöntemlerini karşılaştırmak.
- [x] LLM-only LaTeX kapsamında eksik atıf, geçersiz girdi ve API hata senaryolarını test etmek.
- [ ] Reference Formatter ve RAG için eksik bilgi/hata senaryolarını test etmek.
- [x] Pilot sonuçlarına göre LaTeX dönüşüm promptunu iyileştirmek.
- [ ] İlerleyen modüllerde gerektiğinde prompt iyileştirmeleri uygulamak.
- [ ] Güvenlik kontrollerini tamamlamak.
- [ ] Kod tekrarlarını ve gereksiz bileşenleri azaltmak.

## Phase 6 — Finalization

- [ ] README.md dosyasını tamamlamak.
- [ ] PROJECT_CONTEXT.md dosyasını güncellemek.
- [ ] DECISIONS.md dosyasını kontrol etmek.
- [ ] TASKS.md dosyasını son duruma göre güncellemek.
- [ ] CHANGELOG.md dosyasını tamamlamak.
- [ ] Örnek girdi ve çıktıları eklemek.
- [ ] Evaluation sonuçlarını raporlamak.
- [ ] Temiz bir ortamda proje kurulumunu doğrulamak.
- [ ] Repository güvenlik ve düzen kontrolü yapmak.
- [ ] Sınırlılıkları ve gelecek çalışmaları açıklamak.
- [ ] Final demo ve sunumu hazırlamak.
- [ ] v1.0.0 sürümünü oluşturmak.
- [ ] Final teslimi gerçekleştirmek.

---

## Learning and Development Roadmap

Geliştirme süreci aşağıdaki 18 aşamalı yol haritasına
göre yürütülecektir.

### Stage 1 — Project Scope and Environment Planning

- [x] 1.1 Proje kapsamı ve geliştirme yaklaşımı.
- [x] 1.2 uv ve Python ortam yönetimi.
- [x] 1.3 TOML, pyproject.toml ve uv.lock.

### Stage 2 — Git and GitHub Foundation

- [x] 2.1 Git ve GitHub temelleri.
- [x] 2.2 Git kurulumu ve kullanıcı yapılandırması.
- [x] 2.3 GitHub hesabı ve repository oluşturma.
- [x] 2.4 Uygulamalı Git ve branch işlemleri.

### Stage 3 — Project Foundation and Documentation

- [x] 3.1 Proje klasör yapısının kesinleştirilmesi.
- [x] 3.2 uv ile Python projesinin başlatılması.
- [x] 3.3 Proje dokümantasyonunun tamamlanması.
  - [x] PROJECT_CONTEXT.md
  - [x] DECISIONS.md
  - [x] TASKS.md
  - [x] README.md
  - [x] CHANGELOG.md
- [x] 3.4 İlk proje commit'leri ve sürüm oluşturma.

### Stage 4 — LLM and API Integration

- [x] 4.1 LLM araştırması ve model adayının belirlenmesi.
- [x] 4.2 Model performansının ön değerlendirilmesi.
- [x] 4.3 Model ve API sağlayıcısının kesinleştirilmesi.
- [x] 4.4 API, token, mesajlar ve model parametreleri.
- [x] 4.5 Groq bağlantısı ve ilk API testi.
- [x] 4.6 Modüler ve güvenli LLM istemcisinin geliştirilmesi.
- [x] 4.7 Hata yönetimi ve entegrasyon testleri.
- [x] 4.8 LLM geliştirme commit ve push işlemleri (159ae09); sürüm dokümantasyonu 5.6'da topluca hazırlanır.

### Stage 5 — Prompt Engineering and LLM-only LaTeX Converter

- [x] 5.1 Prompt Engineering ve dönüşüm kuralları.
- [x] 5.2 System Prompt, User Prompt ve few-shot tasarımı.
- [x] 5.3 YAML tabanlı prompt yönetimi ve PromptBuilder (639403d).
- [x] 5.4 LaTeXConverter servisi ve çoklu mesaj desteği (00e744c).
- [x] 5.5 Pilot değerlendirme, prompt iyileştirmesi ve regression testleri (891ebc6).
- [x] 5.6 Dokümantasyonun yerel projeye aktarılması, sürüm doğrulaması, commit ve v0.2.0 etiketi.

Not: Pilot değerlendirme 30/30 puandır; bağımsız nihai benchmark veya derleme doğrulaması değildir.
Zero-shot/few-shot karşılaştırması kapsamdan çıkarılmıştır; Aşama 15'te LLM-only/RAG karşılaştırması yapılacaktır.

### Stage 6 — Structured Output and Validation

- [x] 6.1 Structured Output kavramı ve ihtiyaç analizi.
- [x] 6.2 JSON Schema ve Pydantic deneyleri (2.14.4).
- [x] 6.3 LaTeXOutput model tasarımı, doğrudan bağımlılık ve otomatik testler (`446d533`).
- [x] 6.4 LLMClient strict schema, structured few-shot, LaTeXConverter sonucu ve evaluation entegrasyonu (`5909172`; 84 test).
- [x] 6.5 LaTeXValidator, doğrulama hata sınıfları ve evaluation hata raporu (`24a513b`; 111 test).
- [x] 6.6 İki gerçek smoke test, 10 senaryolu tam pilot, 30/30 manuel puan ve kayıt (`0f7bbd3`).
- [ ] 6.7 Dokümantasyon, sürüm/lock doğrulaması, regression, GitHub ve v0.3.0 etiketi.

Not: Schema ve temel LaTeX doğrulama hataları 0; derleme/bağımsız benchmark yapılmadı. Reference Formatter, RAG ve arayüz sonraki aşamalardır.

### Stage 7 — Document Ingestion

- [ ] Veri kaynağı seçimi ve doküman yükleme.

### Stage 8 — Preprocessing

- [ ] Parsing, preprocessing ve metadata.

### Stage 9 — Chunking

- [ ] Doküman parçalama yaklaşımı.

### Stage 10 — Embedding

- [ ] Embedding modeli seçimi ve vektör gösterimleri.

### Stage 11 — Vector Store

- [ ] Vektör veri tabanı entegrasyonu.

### Stage 12 — Retrieval

- [ ] Semantic search ve ilgili kuralların getirilmesi.

### Stage 13 — RAG Pipeline

- [ ] Uçtan uca RAG zincirinin oluşturulması.

### Stage 14 — Application Services

- [ ] İki kullanım senaryosunun tamamlanması.

### Stage 15 — Evaluation

- [ ] Karşılaştırmalı testler ve değerlendirme.

### Stage 16 — User Interface

- [ ] Kullanıcı arayüzünün geliştirilmesi.

### Stage 17 — Testing and Refactoring

- [ ] Refactoring, hata yönetimi ve son testler.

### Stage 18 — Finalization

- [ ] Final dokümantasyonu, demo ve teslim.

---

## Version Roadmap

| Stage | Target Version | Description | Status |
|---|---|---|---|
| 1-3 | v0.1.0 | Project Foundation | Completed |
| 4-5 | v0.2.0 | LLM Integration and LaTeX Converter | Completed |
| 6 | v0.3.0 | Structured Output and Validation | Check Point |
| 7-9 | v0.4.0 | Document Processing and Chunking | Planned |
| 10-11 | v0.5.0 | Embedding and Vector Store | Planned |
| 12-13 | v0.6.0 | Retrieval and RAG Pipeline | Planned |
| 14 | v0.7.0 | Complete Application Services | Planned |
| 15 | v0.8.0 | Comparative Evaluation | Planned |
| 16 | v0.9.0 | User Interface | Planned |
| 17 | v1.0.0-rc.1 | Release Candidate | Planned |
| 18 | v1.0.0 | Final MVP | Planned |

Sürüm numaraları gerçek geliştirme ilerlemesine
göre gerektiğinde güncellenebilir.

---

## Milestones

### Milestone 1 — Project Approval and Setup

Target: Day 3

- [x] Proje fikri onaylandı.
- [x] Repository oluşturuldu.
- [x] Öğrenci branch'i oluşturuldu.

### Milestone 2 — Data and Architecture

Target: Day 10

- [ ] Veri kaynakları kesinleştirildi.
- [x] Başlangıç mimarisi belirlendi.
- [ ] İlk parsing ve preprocessing tamamlandı.
- [ ] İlk chunking yaklaşımı uygulandı.

### Milestone 3 — First Working RAG Pipeline

Target: Day 20

- [ ] Retrieval pipeline çalışıyor.
- [x] LLM-only prompt ve LLM entegrasyonu tamamlandı.
- [ ] RAG bağlamı ile prompt ve LLM entegrasyonu tamamlandı.
- [ ] İlk uçtan uca RAG demosu alınabiliyor.

### Milestone 4 — MVP Improvement

Target: Day 30

- [ ] İki temel kullanım senaryosu çalışıyor.
- [ ] Evaluation gerçekleştirildi.
- [ ] README yeterli olgunluğa ulaştı.
- [ ] Proje final teslimine yaklaştı.

### Final Milestone — MVP Delivery

Target: Day 35

- [ ] Çalışan L3 MVP tamamlandı.
- [ ] Dokümantasyon tamamlandı.
- [ ] Kurulum ve kullanım doğrulandı.
- [ ] Repository düzeni kontrol edildi.
- [ ] Demo ve sunum hazırlandı.
- [ ] v1.0.0 sürümü oluşturuldu.

Days 36-45: Ek testler, beklenmeyen sorunlar,
iyileştirme ve final teslimi için güvenlik payı.

---

## Task Management Rules

- Görevler gerçek ilerlemeye göre güncellenmelidir.
- Aynı anda gereksiz sayıda görev başlatılmamalıdır.
- Tamamlanmamış görevler Done durumuna alınmamalıdır.
- Engellenen görevler için neden ve gerekli çözüm
  adımı belirtilmelidir.
- Önemli teknik kararlar DECISIONS.md dosyasına
  kaydedilmelidir.
- Anlamlı geliştirmeler Git commit'leriyle takip
  edilmelidir.
- Önemli sürüm değişiklikleri CHANGELOG.md
  dosyasına işlenmelidir.
- Geliştirme öğrenci branch'i üzerinde
  gerçekleştirilmelidir.
