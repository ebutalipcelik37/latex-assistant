# Tasks

Bu belge, LaTeX Assistant projesindeki görevlerin,
öğrenme aşamalarının, geliştirme ilerlemesinin ve
kilometre taşlarının takip edilmesi için kullanılmaktadır.

Görevler gerçek geliştirme durumuna göre düzenli
olarak güncellenecektir.

## Project Status

- Current Phase: Core Implementation
- Current Stage: 4.4 - LLM and API Integration
- Current Focus: API, token ve model parametreleri
- Target Version: v0.2.0
- Last Updated: 2026-12-22

Repository:
https://github.com/ebutalipcelik37/latex-assistant

Development Branch:
student/ebutalib-celik

---

## Backlog

- [ ] README.md başlangıç sürümünü hazırlamak.
- [ ] CHANGELOG.md başlangıç sürümünü hazırlamak.
- [ ] Gizli bilgi içermeyen .env.example dosyasını hazırlamak.
- [ ] Başlangıç proje klasör yapısını tamamlamak.
- [ ] İlk proje commit'lerini oluşturmak.
- [ ] v0.1.0 sürümünü GitHub üzerinde işaretlemek.
- [ ] LLM sağlayıcısını ve modelini belirlemek.
- [ ] LLM-only LaTeX Converter geliştirmek.
- [ ] Structured output ve doğrulama altyapısını kurmak.
- [ ] Bilgi tabanı dokümanlarını belirlemek.
- [ ] Ingestion ve preprocessing geliştirmek.
- [ ] Chunking stratejisini uygulamak.
- [ ] Embedding ve vector store oluşturmak.
- [ ] Retrieval altyapısını geliştirmek.
- [ ] Tam RAG zincirini oluşturmak.
- [ ] Reference Formatter modülünü tamamlamak.
- [ ] Karşılaştırmalı evaluation gerçekleştirmek.
- [ ] Kullanıcı arayüzünü geliştirmek.
- [ ] Final testlerini ve sunumu hazırlamak.

## In Progress

- [x] Aşama 4.4 API, token, mesajlar ve model parametreleri.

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
- [X] LLM sağlayıcısını ve modelini belirlemek.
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
- [ ] Örnek kullanıcı girdilerini hazırlamak.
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
- [ ] Prompt şablonlarını tasarlamak.
- [ ] Context construction yaklaşımını belirlemek.

## Phase 4 — Core Implementation

- [x] LLM API sağlayıcısını ve modeli seçmek.
- [ ] Güvenli LLM API istemcisi geliştirmek.
- [ ] İlk LaTeX dönüşüm promptunu hazırlamak.
- [ ] LLM-only LaTeX Converter geliştirmek.
- [ ] Structured output altyapısı oluşturmak.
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
- [ ] Çıktı doğrulama modüllerini geliştirmek.
- [ ] Basit kullanıcı arayüzünü oluşturmak.
- [ ] LaTeX ve BibTeX çıktılarını indirme özelliği eklemek.

## Phase 5 — Testing and Improvement

- [ ] Evaluation veri setini hazırlamak.
- [ ] Beklenen sonuçları ve değerlendirme kriterlerini
  belirlemek.
- [ ] Unit testleri oluşturmak.
- [ ] Integration testlerini gerçekleştirmek.
- [ ] Retrieval doğruluğunu değerlendirmek.
- [ ] LaTeX çıktı doğruluğunu değerlendirmek.
- [ ] Referans biçimlendirme doğruluğunu değerlendirmek.
- [ ] Bibliyografik bilgilerin korunmasını kontrol etmek.
- [ ] Uygun örneklerde LaTeX derlenebilirliğini
  kontrol etmek.
- [ ] LLM-only ve RAG + LLM yöntemlerini karşılaştırmak.
- [ ] Eksik bilgi ve hata senaryolarını test etmek.
- [ ] Prompt iyileştirmelerini gerçekleştirmek.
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

### Stage 4 — LLM and API Integration

- [x] 4.1 LLM araştırması ve model adayının belirlenmesi.
- [x] 4.2 Model performansının ön değerlendirilmesi.
- [x] 4.3 Model ve API sağlayıcısının kesinleştirilmesi.
- [ ] 4.4 API, token, mesajlar ve model parametreleri.
- [ ] 4.5 Groq bağlantısı ve ilk API testi.
- [ ] 4.6 Modüler ve güvenli LLM istemcisinin geliştirilmesi.
- [ ] 4.7 Hata yönetimi ve entegrasyon testleri.
- [ ] 4.8 Dokümantasyon ve GitHub commit işlemleri.

### Stage 5 — Prompt Engineering

- [ ] Prompt Engineering ve LLM-only LaTeX Converter.

### Stage 6 — Structured Output

- [ ] Structured output ve çıktı doğrulama.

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
| 4-5 | v0.2.0 | LLM Integration and LaTeX Converter | In Progress |
| 6 | v0.3.0 | Structured Output and Validation | Planned |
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
- [ ] Prompt ve LLM entegrasyonu tamamlandı.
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