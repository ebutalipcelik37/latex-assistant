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
yapılacaktır (D012 ile Groq / GPT-OSS 120B olarak kesinleşmiştir). API kullanımı sırasında maliyet,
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
belirlendikten sonra tanımlanacaktır. Groq için bu değişken `GROQ_API_KEY` olarak belirlenmiştir; örnek dosya gerçek anahtar içermemelidir.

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

API entegrasyonu, model parametreleri ve hata yönetimi Aşama 4–5 kapsamında uygulanmıştır. Yapılandırılmış çıktı ve derleme/doğrulama altyapısı sonraki aşamalarda gerçekleştirilecektir.

**Status:** Confirmed

---

## D013 — YAML Prompt Management and Few-shot Messages

**Decision:**

Türkçe System Prompt, dinamik User Prompt şablonu ve beş few-shot girdi/çıktı örneği `config/prompts.yaml` içinde merkezi olarak yönetilir. Örnekler ayrı user/assistant mesaj çiftleri olarak tek API isteğinde gönderilir.

**Reasoning:**

- Talimat, örnek ve kullanıcı girdisini ayrı tutmak; akademik içeriği korumak.
- Promptları Python kodundan bağımsız düzenlemek.
- RAG bağlamının ileride aynı mesaj hazırlama altyapısına eklenmesini kolaylaştırmak.

**Alternatives considered:**

- Örnekleri tek System Prompt içine yerleştirmek.
- Promptları doğrudan Python kodunda tanımlamak.
- Zero-shot ile few-shot arasında ayrı bir karşılaştırma yapmak.

**Consequence:**

`PromptBuilder`, YAML'ı yükler ve doğrular; dinamik alanları doldurur ve mesaj listesi oluşturur. Beş örnekle toplam 12 mesaj hazırlanır. Kurallar LLM'in içerik çözmesini, özetlemesini veya uydurmasını engellemeye yöneliktir; tek başına doğruluk veya güvenlik garantisi değildir. Çıktı varsayılan olarak ham LaTeX parçasıdır. Zero-shot/few-shot karşılaştırması yerine LLM-only/RAG karşılaştırmasına odaklanılacaktır.

**Status:** Revised

Aşama 6 ile ham few-shot çıktısı yerine yapılandırılmış JSON kullanılır; bkz. D019.

---

## D014 — LLM Client Interface and Service Architecture

**Decision:**

`LLMClient.generate(messages: list[dict[str, str]])` tek üretim arayüzü olarak kullanılır. `LaTeXConverter` servisi `PromptBuilder` ve `LLMClient` bağımlılıklarını Dependency Injection ile yönetir ve `LLMResponse` döndürür.

**Reasoning:**

- Mesaj hazırlama ile API iletişimini birbirinden ayırmak.
- Mevcut LLM istemcisini RAG ve Reference Formatter için yeniden kullanabilmek.
- Gerçek API olmadan servis ve hata testlerini yapabilmek.
- Token, model ve süre bilgisini korumak.

**Alternatives considered:**

- Eski generate(user_prompt, system_prompt) metodunun yanında ikinci bir generate_messages metodu.
- Tek sınıfta prompt, API ve dönüşüm mantığını birleştirmek.
- Servisten yalnızca LaTeX metni döndürmek.

**Consequence:**

Eski generate imzası v0.x geliştirme döneminde değiştirilmiş ve çağrıları uyarlanmıştır; ikinci bir üretim metodu tutulmaz. Mesaj listesi ve rolleri API öncesinde doğrulanır. LLMResponse yanıtın tamamlanmasını kontrol eder; LaTeXConversionError tamamlanmayan yanıtı saklar. API hataları üst katmana iletilir. Tamamlanma, LaTeX derlenebilirliğinin garantisi değildir. 20 LLMClient, 23 PromptBuilder ve 10 servis testi (53 toplam) doğrulanmıştır.

**Status:** Revised

Aşama 6 ile isteğe bağlı response_model ve LaTeXConversionResult arayüzü kullanılır; bkz. D018.

---

## D015 — Pilot Evaluation and Prompt Refinement

**Decision:**

10 senaryolu YAML tabanlı LaTeX pilot veri seti ve gerçek model değerlendirme betiği kullanılır. İçerik, LaTeX ve talimat kriterleri manuel olarak 0/1 puanlanır. Teknik tamamlanma, doğruluk, süre ve token tüketimi ayrı kaydedilir.

**Reasoning:**

- Model çıktısının biçim ve anlam açısından değerlendirilmesi.
- Eşdeğer LaTeX sözdizimlerinin katı string eşitliğiyle yanlış reddedilmesini önlemek.
- Sonraki RAG deneyleri için ölçülebilir bir altyapı oluşturmak.

**Alternatives considered:**

- Sadece manuel terminal örnekleri.
- Katı string eşitliğine dayalı puanlama.
- İlk aşamada tam otomatik derleme veya LLM-as-judge.
- Modeli veya model parametrelerini değiştirmek.

**Consequence:**

`data/evals/latex_cases.yaml` ve `scripts/evaluate_latex.py` kullanılır; dry-run API isteği göndermez. Deneyler zaman damgası, model ayarları ve veri seti/prompt SHA-256 özetleriyle JSON olarak kaydedilir. Beklenen kriterler modele gönderilmez. İlk 10 test 28/30, T06/T10 hedefli tekrar 6/6, iyileştirilmiş 10 test 30/30 almıştır. T06 için ek ara işlem yasağı, T10 için açıklayıcı cümleleri koruma kuralı eklenmiştir. Model ayarları değiştirilmemiştir. Bu sonuçlar aynı pilot veri setine aittir; bağımsız nihai değerlendirme veya derleme doğrulaması değildir. Küçük, sentetik ve anahtar içermeyen üç pilot JSON kaydı Git'e alınmıştır; bu, D010'un gizlilik ve büyük/yeniden üretilebilir veri kısıtlarını değiştirmez. Gelecekteki değerlendirmede bağımsız senaryolar kullanılacaktır.

**Status:** Confirmed

---

## D016 — Documentation and Version Checkpoints

**Decision:**

Beş proje belgesi her küçük alt aşama yerine sürüm geçişlerinde topluca güncellenir; anlamlı geliştirme commit'leri aşamalar boyunca korunur.

**Reasoning:**

- Dokümantasyonu gerçek ve anlamlı sürüm değişiklikleriyle tutarlı tutmak.
- Gereksiz belge commit'lerini azaltırken gerçek geliştirme geçmişini korumak.

**Alternatives considered:**

- Her alt aşamada tüm dokümantasyonu düzenlemek.
- Dokümantasyonu yalnızca final tesliminde hazırlamak.

**Consequence:**

Aşama 4–5 geliştirmeleri v0.2.0 sürüm hazırlığında belgelenir. Son test, pyproject.toml, uv.lock, sürüm commit'i ve Git tag tutarlılığı doğrulanır. Belge ve sürüm durumu gerçekleşen çalışmayı yansıtır; etiket oluşturulmadan yayımlandığı iddia edilmez. Bu karar D011'deki artımlı commit yaklaşımını korur.

**Status:** Confirmed

---

## D017 — Structured Output and Pydantic

**Decision:** Groq JSON Schema strict mode ile Pydantic tabanlı `LaTeXOutput` modeli kullanılır. Pydantic doğrudan bağımlılıktır (`>=2.14.4,<3`).

**Reasoning:** Akademik LaTeX içeriğini uyarılardan ayırmak; çıktı sözleşmesini tek bir modelden üretmek ve ileride Reference Formatter gibi bileşenlere aynı yaklaşımı uygulamak.

**Alternatives considered:** Ham metin, yalnızca prompt ile JSON, elle tutulan ayrı schema.

**Consequence:** `latex: str`, `warnings: list[str]` zorunludur; strict tip, extra forbid ve boş/yalnızca boşluk LaTeX kontrolü uygulanır. JSON Schema Pydantic modelinden üretilir; özel boşluk validator'ı otomatik olarak schema'ya yansımaz ve yerelde çalışır. Geçerli schema akademik doğruluk anlamına gelmez.

**Status:** Confirmed (`446d533`)

---

## D018 — Reusable Client and Validated Conversion Result

**Decision:** Tek `LLMClient.generate(messages, *, response_model=None)` arayüzü korunur. İsteğe bağlı Pydantic model verilirse strict JSON Schema gönderilir; verilmezse önceki normal metin akışı kullanılabilir. LaTeXConverter, `LaTeXConversionResult` içinde doğrulanmış `output` ve ham `response` nesnelerini döndürür.

**Reasoning:** API katmanını LaTeX'e özel kurallardan ayırmak, tekrar kullanımı ve Dependency Injection yaklaşımını korumak.

**Alternatives considered:** İkinci generate metodu, LaTeX'e özel istemci, ham yanıtı kaybetmek.

**Consequence:** `LLMResponse` korunur. Servis kullanıcısı `result.output.latex`, `result.output.warnings` ve `result.response` üzerinden bilgi alır; eski servis dönüş arayüzü v0.x döneminde değiştirilmiştir.

**Status:** Confirmed (`5909172`; D014'ün revizyonu)

---

## D019 — Structured Few-shot Prompt Examples

**Decision:** YAML içindeki beş örneğin `output` alanı yapılandırılmış model biçimine geçirilir, PromptBuilder örnekleri doğrular ve JSON olarak assistant mesajlarına aktarır.

**Reasoning:** Prompt örnekleriyle API schema sözleşmesini uyumlu tutmak; modelin uyarıları LaTeX metnine karıştırmasını önlemek.

**Alternatives considered:** Ham LaTeX örneklerini aynı bırakmak, JSON metnini elle kodlamak.

**Consequence:** Beş few-shot çift ve 12 mesaj korunur. Pydantic doğrulaması ve JSON serileştirme ile tekrar azaltılır. Eksik citation key ayrı warnings alanında gösterilir.

**Status:** Confirmed (`5909172`; D013'ün ilgili kısmının revizyonu)

---

## D020 — Layered Output Validation and Error Handling

**Decision:** Tamamlanma kontrolünden sonra Pydantic JSON doğrulaması ve ardından bağımsız `LaTeXValidator` temel yapısal kontrolü uygulanır.

**Reasoning:** Biçim, tamamlanma ve LaTeX yapısal hatalarını ayrı belirlemek; servisi test edilebilir tutmak.

**Alternatives considered:** Yalnızca schema, ilk aşamada TeX derleyicisi, otomatik onarım/yeniden deneme.

**Consequence:** `LaTeXConversionError`, `LaTeXOutputValidationError` ve `LaTeXSyntaxValidationError` ayrı hata türleridir. Hata bağlamında ham yanıt; yapısal hatada doğrulanmış çıktı ve konum bilgili sorunlar korunur. Validator temel süslü parantez, açık matematik ayraçları, ortam eşleşmesi ve Markdown çiti kontrolü yapar; yorum ve literal içerik dikkate alınır. Dollar ayraçları, makro/paket semantiği ve otomatik derleme kapsam dışıdır. Uygulama otomatik onarım veya yeniden deneme eklemez.

**Status:** Confirmed (`24a513b`)

---

## D021 — Structured Output Pilot Evaluation

**Decision:** Mevcut pilot veri seti, ayarlar ve manuel üç kriter korunur; değerlendirme betiği schema ve LaTeX hatalarını ayrı kaydeder. Önceki deney kayıtları değiştirilmez.

**Reasoning:** Çıktı sözleşmesinin güvenilirliğini içerik başarısından ayırmak ve karşılaştırma geçmişini korumak.

**Alternatives considered:** Yeni pilot veri seti, farklı model, yalnızca otomatik başarı ölçümü.

**Consequence:** 111 otomatik test ve 10/10 tamamlanan gerçek pilot; 0 schema, 0 LaTeX yapısal doğrulama, 0 API hatası; 30/30 onaylı manuel puan. Yeni kayıt strict schema ve temel doğrulama sürümünü, ham yanıtı ve çıktı/hata bilgilerini saklar. Aynı pilot bağımsız nihai benchmark değildir. Uyarı dili ayrıca puanlanmamıştır.

**Status:** Confirmed (`0f7bbd3`; v0.3.0 sürüm hazırlığı)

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
- Bağımsız nihai LLM-only/RAG evaluation veri seti ve metrikleri (pilot yöntem D015 kapsamında belirlenmiştir).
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
