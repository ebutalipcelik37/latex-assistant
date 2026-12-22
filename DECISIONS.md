# Decisions

Bu belge, LaTeX Assistant projesinde alınan önemli
teknik ve mimari kararları, gerekçelerini,
değerlendirilen alternatifleri ve sonuçlarını
kayıt altına almak için kullanılmaktadır.

Karar durumları:

- Proposed: Henüz kesinleşmemiş karar.
- Confirmed: Onaylanmış karar.
- Revised: Sonradan değiştirilmiş karar.

---

## D001 — MVP Scope

**Decision:**

Projenin iki temel kullanım senaryosuna sahip
bir L3 seviyesinde MVP olarak geliştirilmesi.

- LaTeX Converter
- Reference Formatter

**Reasoning:**

- Gerçek bir akademik ihtiyaca çözüm sunmak.
- Proje kapsamını yönetilebilir tutmak.
- Eğitim süresi içerisinde çalışan bir uygulama
  geliştirmek.
- İki kullanım senaryosunun ortak RAG
  altyapısından yararlanmasını sağlamak.

**Alternatives considered:**

- Yalnızca LaTeX dönüştürücü geliştirilmesi.
- Yalnızca referans asistanı geliştirilmesi.
- Genel amaçlı akademik araştırma asistanı.
- Tam kapsamlı LaTeX editörü.

**Consequence:**

Geliştirme çalışmaları iki temel kullanım senaryosu
ile sınırlandırılacaktır. Math OCR, fine-tuning ve
genel akademik makale yazımı MVP dışında tutulacaktır.

**Status:** Confirmed

---

## D002 — RAG-based Approach

**Decision:**

Akademik LaTeX ve referans kurallarının sisteme
aktarılmasında Retrieval-Augmented Generation
(RAG) yaklaşımının kullanılması.

**Reasoning:**

- Dergiye özgü referans kurallarından yararlanmak.
- Yeni dokümanların model yeniden eğitilmeden
  bilgi tabanına eklenebilmesini sağlamak.
- Çıktı üretimini ilgili akademik kurallarla
  desteklemek.
- Model eğitimi için gereken donanım ve veri
  ihtiyacını azaltmak.

**Alternatives considered:**

- LLM-only yaklaşımı.
- Fine-tuning.
- Sıfırdan model eğitimi.
- Yalnızca kural tabanlı bir sistem.

**Consequence:**

Doküman işleme, chunking, embedding, vector store,
retrieval ve LLM generation bileşenlerinden oluşan
bir RAG zinciri geliştirilecektir.

Fine-tuning ve sıfırdan model eğitimi ilk MVP
kapsamında kullanılmayacaktır.

**Status:** Confirmed

---

## D003 — Baseline and Comparative Evaluation

**Decision:**

LLM-only yöntemi ile RAG + LLM yönteminin
karşılaştırmalı olarak değerlendirilmesi.

**Reasoning:**

- RAG yaklaşımının gerçek katkısını ölçmek.
- Basit LaTeX dönüşümlerinde retrieval işleminin
  gerekliliğini değerlendirmek.
- Projeye deneysel bir değerlendirme boyutu
  kazandırmak.
- Teknik kararları yalnızca varsayımlara değil,
  test sonuçlarına dayandırmak.

**Alternatives considered:**

- Yalnızca RAG tabanlı sistemin değerlendirilmesi.
- Yalnızca manuel örnek çıktı incelemesi.
- Büyük ölçekli benchmark çalışması.

**Consequence:**

İki yöntem mümkün olduğunca aynı model, aynı test
girdileri ve aynı üretim parametreleri kullanılarak
karşılaştırılacaktır.

RAG yönteminin daha başarılı olacağı önceden
varsayılmayacaktır.

Kesin test sayısı ve değerlendirme yöntemi ilgili
geliştirme aşamasında belirlenecektir.

**Status:** Confirmed

---

## D004 — Local Development and API-based LLM

**Decision:**

Projenin yerel Windows bilgisayarında VS Code
kullanılarak geliştirilmesi ve LLM entegrasyonunda
API tabanlı yaklaşımın tercih edilmesi.

**Reasoning:**

- Kalıcı bir geliştirme ortamı sağlamak.
- Git ve GitHub işlemlerini kolaylaştırmak.
- Google Colab oturum sınırlamalarından kaçınmak.
- Güçlü GPU donanımına olan ihtiyacı azaltmak.
- LLM hesaplamalarını API sağlayıcısına bırakmak.

**Alternatives considered:**

- Google Colab merkezli geliştirme.
- Bulut sunucusunda geliştirme.
- Yerel büyük dil modeli kullanımı.

**Consequence:**

Doküman hazırlama, retrieval ve uygulama yönetimi
yerel ortamda gerçekleştirilecektir.

LLM sağlayıcısı ve model seçimi daha sonra
yapılacaktır. API kullanımı sırasında maliyet,
erişim ve veri gizliliği dikkate alınacaktır.

**Status:** Confirmed

---

## D005 — Dependency Management with uv

**Decision:**

Python proje ve bağımlılık yönetiminde uv
kullanılması.

**Reasoning:**

- Öğretim elemanının önerisine uyum sağlamak.
- Sanal ortam ve bağımlılık yönetimini
  bütünleştirmek.
- Paket sürümlerinin uyumluluğunu yönetmek.
- Tekrar üretilebilir bir geliştirme ortamı
  oluşturmak.
- Bağımlılık değişikliklerini Git üzerinden
  takip edebilmek.

**Alternatives considered:**

- pip + venv + requirements.txt
- Conda
- Poetry

**Consequence:**

Proje bağımlılıkları pyproject.toml dosyasında
tanımlanacak, çözümlenmiş bağımlılık sürümleri
uv.lock dosyasında saklanacaktır.

Yerel sanal ortam uv tarafından yönetilecektir.

Kütüphaneler ihtiyaç duyuldukça uv add komutuyla
eklenecektir.

requirements.txt dosyasına ihtiyaç duyulması
halinde bu dosya uv üzerinden türetilecektir.

**Status:** Confirmed

---

## D006 — Python Version Selection

**Decision:**

Başlangıç geliştirme ortamında Python 3.12
ailesinin kullanılması.

Kurulan Python sürümü: 3.12.16

**Reasoning:**

- Yapay zekâ kütüphaneleriyle ilgili olası
  uyumluluk risklerini azaltmak.
- Kararlı bir geliştirme ortamı oluşturmak.
- Projeyi belirli bir Python sürüm ailesi
  üzerinde test etmek.
- Bilgisayardaki mevcut Python 3.13 kurulumunu
  değiştirmeden ayrı bir ortam oluşturmak.

**Alternatives considered:**

- Python 3.10
- Python 3.11
- Mevcut Python 3.13 kurulumu
- Python 3.14

**Consequence:**

pyproject.toml dosyasında Python sürüm gereksinimi
>=3.12,<3.13 olarak tanımlanmıştır.

.python-version dosyasında 3.12 sürüm ailesi
belirtilmiştir.

Python 3.12.16 ile yerel sanal ortam oluşturulmuş
ve uv run komutuyla doğrulanmıştır.

Diğer Python sürümleriyle uyumluluk henüz test
edilmemiştir.

**Status:** Confirmed

---

## D007 — Modular Application Architecture

**Decision:**

Projenin modüler ve sorumlulukları ayrılmış bir
uygulama mimarisiyle geliştirilmesi.

**Reasoning:**

- Kod okunabilirliğini artırmak.
- Hata tespitini ve test işlemlerini kolaylaştırmak.
- Bileşenlerin bağımsız geliştirilmesini sağlamak.
- İki kullanım senaryosunda ortak bileşenlerden
  yararlanmak.
- Gelecekteki geliştirmeleri kolaylaştırmak.

**Alternatives considered:**

- Tek Python dosyası içerisinde geliştirme.
- Notebook merkezli uygulama.
- Mikroservis tabanlı karmaşık sistem mimarisi.

**Consequence:**

Uygulama kodları app/ klasöründe tutulacaktır.

İhtiyaçlar doğrultusunda ingestion, retrieval,
generation, services, validation ve evaluation
modülleri oluşturulacaktır.

Kullanıcı arayüzü uygulamanın çekirdek iş
mantığından ayrı tutulacaktır.

Gereksiz boş modüller oluşturulmayacak, klasörler
geliştirme ilerledikçe eklenecektir.

**Status:** Confirmed

---

## D008 — Configuration Management

**Decision:**

Proje yapılandırması için TOML, uygulama
parametrelerinin yönetimi için YAML kullanılması.

**Reasoning:**

- Proje bağımlılıkları ile uygulama davranışını
  birbirinden ayırmak.
- Parametrelerin Python koduna müdahale etmeden
  değiştirilebilmesini sağlamak.
- Deneylerin tekrar üretilebilirliğini artırmak.
- Prompt ve retrieval ayarlarını merkezi olarak
  yönetmek.

**Alternatives considered:**

- Bütün ayarların Python kodunda tanımlanması.
- Yalnızca JSON kullanılması.
- Bütün yapılandırmaların TOML ile yönetilmesi.

**Consequence:**

pyproject.toml dosyası proje bilgilerini ve
Python bağımlılıklarını içerecektir.

Uygulama ayarları, model parametreleri,
retrieval parametreleri ve prompt şablonları
uygun YAML dosyalarında saklanacaktır.

API anahtarları yapılandırma dosyalarına açık
biçimde yazılmayacaktır.

**Status:** Confirmed

---

## D009 — GitHub and Branch Strategy

**Decision:**

Projenin Public bir GitHub repository üzerinde
geliştirilmesi ve öğrenciye ait ayrı bir branch
kullanılması.

Repository:
https://github.com/ebutalipcelik37/latex-assistant

Development Branch:
student/ebutalib-celik

**Reasoning:**

- Öğretim elemanının GitHub kullanım kurallarına
  uyum sağlamak.
- Projenin gelişim sürecini görünür kılmak.
- Öğretim elemanının projeyi uzaktan takip
  edebilmesini sağlamak.
- Ana branch'i doğrudan geliştirmelerden korumak.

**Alternatives considered:**

- Yalnızca yerel Git repository kullanımı.
- Private GitHub repository.
- Doğrudan main branch üzerinde geliştirme.
- Çok sayıda ek geliştirme branch'i kullanılması.

**Consequence:**

Repository öğretim elemanının talebi doğrultusunda
Public olarak oluşturulmuştur.

Tüm geliştirme işlemleri student/ebutalib-celik
branch'i üzerinde gerçekleştirilecektir.

main branch üzerine doğrudan geliştirme ve push
yapılmayacaktır.

**Status:** Confirmed

---

## D010 — API Key and Data Security

**Decision:**

API anahtarlarının, hassas verilerin ve yerel
çalışma ortamının GitHub dışında tutulması.

**Reasoning:**

- Repository'nin herkese açık olması.
- API anahtarlarının yetkisiz kullanımını önlemek.
- Yayımlanmamış akademik içerikleri korumak.
- Doküman paylaşım izinlerine uymak.
- Gereksiz büyük dosyaların repository'ye
  eklenmesini önlemek.

**Alternatives considered:**

- API anahtarlarının Python koduna yazılması.
- API anahtarlarının YAML dosyalarında tutulması.
- Tüm yerel veri ve ortam dosyalarının GitHub'a
  yüklenmesi.

Bu alternatifler güvenlik ve sürdürülebilirlik
nedenleriyle uygun görülmemiştir.

**Consequence:**

.gitignore dosyası oluşturulmuştur.

.env, .venv, yerel vektör veritabanı ve yeniden
üretilebilir veri çıktıları GitHub dışında
tutulacaktır.

.env.example dosyası gerçek anahtar içermeyecektir.
Sağlayıcıya özgü ortam değişkenleri LLM sağlayıcısı
belirlendikten sonra tanımlanacaktır.

Harici API hizmetlerine gönderilen veriler
açısından da gizlilik koşulları değerlendirilecektir.

**Status:** Confirmed

---

## D011 — Incremental Development and Versioning

**Decision:**

Projenin 18 aşamalı artımlı geliştirme planına
göre yürütülmesi ve anlamlı sürüm noktalarının
Git üzerinden takip edilmesi.

**Reasoning:**

- Öğrenme sürecini desteklemek.
- Her bileşenin ayrı ayrı anlaşılmasını sağlamak.
- Hataların daha kolay tespit edilebilmesini
  sağlamak.
- Gerçek geliştirme geçmişini görünür kılmak.
- Gereksiz dosya sürümlerinin oluşmasını önlemek.

**Alternatives considered:**

- Projenin tamamının tek seferde kodlanması.
- Bütün kodların tek commit ile yüklenmesi.
- Her değişiklik için ayrı dosya kopyaları
  oluşturulması.

**Consequence:**

Anlamlı geliştirme noktalarında commit ve push
işlemleri gerçekleştirilecektir.

Önemli kilometre taşlarında proje sürümü
güncellenecek, Git tag oluşturulacak ve
CHANGELOG.md dosyası güncellenecektir.

İlk hedef sürüm v0.1.0, final MVP sürümü
v1.0.0 olarak planlanmıştır.

Her dosyanın tek bir güncel sürümü bulunacak,
geçmiş değişiklikler Git üzerinden takip
edilecektir.

**Status:** Confirmed

---
## D012 — LLM Model and API Provider Selection

**Decision:**

GPT-OSS 120B modelinin Groq API üzerinden kullanılması.

**Reasoning:**

- Matematiksel ve akademik içeriklerde başarılı olması.
- LaTeX ve BibTeX üretim yeteneği.
- Altı senaryolu ön değerlendirmede 10/12 puan alması.
- Yerel yüksek performanslı GPU gerektirmemesi.
- Kontrollü API maliyeti ve kullanım kolaylığı.

**Alternatives considered:**

- GPT-OSS 20B.
- Yerel dil modeli kullanımı.
- Alternatif API sağlayıcıları.

**Consequence:**

LLM-only ve RAG tabanlı üretim süreçlerinde başlangıç modeli olarak openai/gpt-oss-120b kullanılacaktır.

API entegrasyonu, model parametreleri, çıktı doğrulama ve hata yönetimi sonraki geliştirme aşamalarında gerçekleştirilecektir.

**Status:** Confirmed

---

## Pending Technical Decisions

Aşağıdaki konular ilgili geliştirme aşamalarında
değerlendirilecektir:

- RAG framework seçimi.
- Doküman parser seçimi.
- Bilgi tabanı dokümanlarının seçimi.
- Desteklenecek referans stilleri.
- Chunking stratejisi ve parametreleri.
- Embedding modeli seçimi.
- Vector store seçimi.
- Retrieval stratejisi ve top-k değeri.
- Structured output ve doğrulama yöntemleri.
- Evaluation veri seti ve metrikleri.
- Kullanıcı arayüzü teknolojisi.

Bu konulardaki başlangıç önerileri kesinleşmiş
teknik kararlar olarak kabul edilmemektedir.

---

## Writing Rules

- Her önemli teknik karar gerekçesiyle birlikte
  kaydedilmelidir.
- Değerlendirilen alternatifler belirtilmelidir.
- Kararın uygulama üzerindeki etkileri açıklanmalıdır.
- Kesinleşmemiş kararlar Proposed olarak işaretlenmelidir.
- Önemli bir karar değiştiğinde eski karar silinmemeli,
  Revised olarak güncellenmelidir.
- Yalnızca gerçekten alınmış kararlar kaydedilmelidir.