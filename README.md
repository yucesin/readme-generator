# README Generator

Proje klasörünü tarayıp otomatik README.md oluşturan Python CLI aracı.

## Özellikler

- Proje dilini otomatik algılar (Python, JavaScript, TypeScript, Rust, Go, Java, C#, Ruby, PHP)
- Dosya yapısını ağaç şeklinde gösterir
- Kurulum ve çalıştırma komutlarını dile göre ekler
- Jinja2 şablon motoru ile dinamik içerik üretir

## Kurulum

```bash
pip install -e .

## Kullanım
readme-gen
# veya
python -m readme_generator.cli

##Geliştirme
python fix_detector.py  # detector.py'yi düzeltir
python setup_files.py   # tüm dosyaları yeniden oluşturur

##Lisans
MIT