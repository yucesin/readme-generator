# Changelog

## [0.2.0] - 2026-12-23

### Eklenenler
- Interaktif mod (--interactive): kullanicidan aciklama, yazar, lisans, ek ozellikler ister
- --version parametresi (surum bilgisi gosterir)
- --output parametresi (cikti dosyasini secme)
- Jinja2 sablonu interaktif verileri destekleyecek sekilde guncellendi

## [0.1.0] - 2026-12-22

### Eklenenler
- 14 programlama dilini otomatik algılama (Python, JavaScript, TypeScript, Rust, Go, Java, C#, Ruby, PHP, Swift, Kotlin, Dart, C++, Elixir)
- Kütüphane ve dosya analizi ile otomatik özellik çıkarımı
- Dinamik badge üretimi (Python sürümü, lisans, platform)
- Git entegrasyonu ile otomatik GitHub linki tespiti
- Dosya yapısını ağaç şeklinde gösterme
- Dile özel kurulum ve çalıştırma komutları
- Jinja2 şablon motoru ile dinamik README üretimi
- pytest ile 18 birim testi
- GitHub Actions CI/CD pipeline (4 Python sürümünde otomatik test)
- PyPI'de yayımlanma (`pip install yucesin-readme-gen`)

### Teknik Detaylar
- Click CLI framework
- Jinja2 template engine
- setuptools + twine ile paketleme
- ubuntu-24.04 runner pin'li CI