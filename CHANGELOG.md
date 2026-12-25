# Changelog

Bu belge, LaTeX Assistant projesinin geliştirme
sürecindeki önemli değişiklikleri, sürümleri ve
kilometre taşlarını kayıt altına almak için
kullanılmaktadır.

Her küçük commit bu belgeye eklenmez. Yalnızca
önemli özellikler, teknik değişiklikler, hata
düzeltmeleri ve milestone seviyesindeki gelişmeler
kaydedilir.

Projenin sürüm yönetiminde Semantic Versioning
(SemVer) yaklaşımı temel alınmaktadır.

- MAJOR: Geriye uyumsuz önemli değişiklikler.
- MINOR: Geriye uyumlu yeni işlevler.
- PATCH: Geriye uyumlu hata düzeltmeleri.

0.x.x sürümleri başlangıç geliştirme dönemini,
1.0.0 sürümü ise ilk tamamlanmış MVP'yi temsil
etmektedir.

---

## [v0.3.0] — 2026-12-25 — Structured Output and Validation


### Added

- Doğrudan Pydantic bağımlılığı ve katı `LaTeXOutput` modeli: LaTeX, ayrı warnings, zorunlu alanlar, ek alan yasağı, boş metin kontrolü.
- Groq JSON Schema strict mode; isteğe bağlı response_model ile genel LLMClient arayüzü.
- `LaTeXConversionResult` ile doğrulanmış çıktı ve ham LLMResponse ayrımı.
- Bağımsız `LaTeXValidator`: temel parantez, ortam, açık matematik ayraçları ve Markdown çiti kontrolleri; yorum/literal içerik desteği.
- Katmanlı schema ve LaTeX yapısal doğrulama hata sınıfları ve diagnostik bilgiler.
- 111 başarılı otomatik test; önceki sürümde 53 test.
- İki gerçek smoke test ve 10 senaryolu yapılandırılmış pilot deney kaydı.

### Changed

- YAML few-shot örnekleri yapılandırılmış çıktı modeline uyarlandı; beş çift, 12 mesaj korundu.
- LaTeXConverter artık `LaTeXConversionResult` döndürür; önceki doğrudan LLMResponse servis arayüzü değiştirilmiştir.
- Evaluation sonuçlarında ham JSON, doğrulanmış çıktı, schema/LaTeX hata ayrımı ve doğrulama yöntemi bilgisi tutulur.
- Önceki pilot veri seti, model ayarları ve manuel üç kriter korundu; Aşama 6 pilotu 10/10 tamamlandı, 30/30 manuel puan, sıfır doğrulama/API hatası.
- Yeni pilot toplam 20.528 token; ortalama 1,448 sn, medyan 0,470 sn. Önceki iyileştirilmiş koşu 19.980 token. Tek koşu üzerinden nedensel hız iddiası yoktur.

### Notes

- Geliştirme commit'leri: `446d533`, `5909172`, `24a513b`, `0f7bbd3`.
- Pilot sonucu: `data/evals/results/llm_only_20261225T124404_282890Z.json`.
- v0.2.0 etiketi `dc5381f` üzerinde korunur. 6.7 kapanışında sürüm/lock, regression ve Git etiketi kontrol edilecektir.
- Schema ve temel yapısal kontrol, derlenebilirlik veya akademik doğruluğu garanti etmez. RAG, Reference Formatter, arayüz ve bağımsız değerlendirme henüz uygulanmadı.

---

## [v0.2.0] — 2026-12-24 — LLM Integration and LaTeX Converter



### Added

- Groq API üzerinden GPT-OSS 120B entegrasyonu; ön model değerlendirmesi 10/12.
- YAML model ayarları (app.yaml), ortam değişkeninden GROQ_API_KEY yükleme ve API hata yönetimi.
- LLMClient, LLMResponse, yanıt tamamlanma kontrolü, model/token/süre ölçümü.
- Türkçe System Prompt, dinamik User Prompt ve beş few-shot mesaj çifti içeren prompts.yaml.
- PromptBuilder: YAML doğrulama, yer tutucuların denetimi, mesaj listesinin hazırlanması.
- LaTeXConverter servisi: Dependency Injection, tamamlanma kontrolü ve LaTeXConversionError.
- LLM-only gerçek uçtan uca dönüşüm desteği.
- 10 senaryolu YAML pilot veri seti ve dry-run/gerçek evaluation betiği.
- Zaman damgalı üç JSON deney kaydı, model ayarları, SHA-256 özetleri ve manuel üç kriterli puanlama.
- 53 başarılı otomatik test: 20 LLMClient, 23 PromptBuilder, 10 LaTeXConverter.

### Changed

- generate(user_prompt, system_prompt) arayüzü tek generate(messages) metoduna dönüştürüldü; eski imza tutulmadı.
- İlk prompt pilotunda 28/30 puan elde edildi. T06 ve T10 hatalarına yönelik iki kural eklendi; hedefli tekrar 6/6, tam tekrar 30/30 puan aldı.
- Aşama 4–5 dokümantasyonu sürüm geçişinde topluca güncellendi.
- Aynı pilot senaryolar için ilk/tam tekrar toplam token 14.798/19.980 ve ortalama istek süresi 0,709/2,305 sn olarak kaydedildi.

### Security

- API anahtarı Python/YAML içine yazılmadan ortam değişkeninden yüklenir.
- Mesaj listesi, rol ve içerik API isteğinden önce doğrulanır; geçersiz girdiler için model isteği oluşturulmaz.
- Gizli olmayan sentetik pilot kayıtları sürüm geçmişine dahil edilmiş, hassas akademik içerikler ve gerçek API anahtarları kapsam dışında tutulmuştur.

### Notes

- Geliştirme commit'leri: 159ae09, 639403d, 00e744c, 891ebc6.
- Gerçek pilot değerlendirmede her iki tam koşuda 10/10 API yanıtı tamamlanmıştır.
- 30/30 aynı pilot veri setinde manuel değerlendirmedir; derleme doğrulaması veya bağımsız başarı ölçümü değildir.
- Zero-shot/few-shot karşılaştırması yapılmamıştır; LLM-only/RAG karşılaştırması Aşama 15'te planlıdır.
- Structured output, LaTeX doğrulaması, RAG altyapısı, Reference Formatter ve UI henüz tamamlanmamıştır.
- v0.2.0 etiketi `dc5381f` commit’inde oluşturuldu.

---

## [v0.1.0] — 2026-12-22 — Project Foundation

Target Version: v0.1.0

### Added

- LaTeX Assistant projesinin kapsamı ve temel
  kullanım senaryoları belirlendi.
- 18 aşamalı öğrenme ve geliştirme yol haritası
  oluşturuldu.
- GitHub repository oluşturuldu.
- Öğrenci geliştirme branch'i oluşturuldu.
- Yerel ve uzak repository bağlantısı kuruldu.
- Python 3.12.16 geliştirme ortamı hazırlandı.
- uv tabanlı Python proje altyapısı oluşturuldu.
- pyproject.toml dosyası yapılandırıldı.
- .python-version dosyası oluşturuldu.
- uv.lock dosyası oluşturuldu.
- Yerel Python sanal ortamı oluşturuldu ve
  doğrulandı.
- Modüler proje mimarisi planlandı.
- PROJECT_CONTEXT.md başlangıç sürümü hazırlandı.
- DECISIONS.md başlangıç sürümü hazırlandı.
- TASKS.md başlangıç sürümü hazırlandı.
- README.md başlangıç sürümü hazırlandı.
- CHANGELOG.md dosyası oluşturuldu.

### Changed

- Yerel proje konumu, OneDrive senkronizasyonundan
  kaynaklanabilecek sorunları azaltmak amacıyla
  OneDrive dışındaki bir klasöre taşındı.
- Python ortam yönetiminde uv tabanlı yaklaşım
  benimsendi.
- Proje yapılandırması Python 3.12 sürüm ailesini
  destekleyecek şekilde düzenlendi.

### Security

- .gitignore dosyası oluşturuldu.
- Gerçek API anahtarlarının repository dışında
  tutulması kararlaştırıldı.
- Yerel sanal ortam, geçici dosyalar ve yeniden
  üretilebilir veri çıktıları Git takibi
  dışında tutuldu.
- Kaynak dokümanların paylaşım izinlerine
  uyulması kararlaştırıldı.

### Notes

- Proje önerisi öğretim elemanı tarafından
  onaylanmıştır.
- Repository, öğretim elemanının talebi
  doğrultusunda Public olarak oluşturulmuştur.
- Geliştirme student/ebutalib-celik branch'i
  üzerinde gerçekleştirilecektir.
- LLM sağlayıcısı, embedding modeli, RAG
  framework, vector store ve kullanıcı arayüzü
  teknolojisi henüz kesinleşmemiştir.
- LaTeX Converter ve Reference Formatter
  modüllerinin implementasyonuna henüz
  başlanmamıştır.
- İlk hedef proje sürümü v0.1.0'dır.

---

## Changelog Rules

- Yalnızca gerçekten tamamlanmış değişiklikler
  kaydedilmelidir.
- Henüz yayımlanmamış geliştirmeler Unreleased
  başlığı altında tutulmalıdır.
- Yeni bir sürüm oluşturulduğunda sürüm numarası
  ve gerçek yayın tarihi belirtilmelidir.
- En güncel sürüm belgenin üst kısmında
  bulunmalıdır.
- Küçük commitlerin tamamı tekrar yazılmamalıdır.
- Önemli hata düzeltmeleri gerektiğinde Fixed
  kategorisinde açıklanmalıdır.
- Güvenlik ile ilgili değişiklikler Security
  kategorisinde belirtilmelidir.
- Sürüm bilgisi, pyproject.toml, Git tag ve
  CHANGELOG.md arasında tutarlı olmalıdır.
