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
- Final MVP hedefi v1.0.0'dır.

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