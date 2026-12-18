# README Generator

Proje klasörünü tarayıp otomatik README.md oluşturan Python CLI aracı.

## 🚀 Özellikler

- Proje dilini otomatik algılar (Python, JavaScript, TypeScript, Rust, Go, Java, C#, Ruby, PHP)
- Kütüphanelere ve dosya isimlerine bakarak **otomatik özellik çıkarımı** yapar
- Dosya yapısını ağaç şeklinde gösterir
- Kurulum ve çalıştırma komutlarını dile göre ekler
- Jinja2 şablon motoru ile dinamik içerik üretir

## 📦 Kurulum

```bash
pip install -e .


## 🎯 Kullanım

Herhangi bir proje klasörüne gidin:

```bash
cd benim-projem

Ardından README oluşturun:
python -m readme_generator.cli

Veya kısayol komutu (kurulum sonrası):
readme-gen

Program klasördeki dosyaları tarar ve otomatik olarak README.md dosyası oluşturur.

## Örnek
mkdir yeni-proje
cd yeni-proje
echo "flask==3.0.0" > requirements.txt
mkdir src
touch src/main.py

python -m readme_generator.cli
# → README.md oluşturuldu!

Oluşan README:
# yeni-proje

## Özellikler
- Web API (Flask)
- Ana Uygulama

## Kurulum
    pip install -r requirements.txt

## Kullanım
    python main.py

##Geliştirme
# Bağımlılıkları kur
pip install click jinja2

# Test et
python -m readme_generator.cli

# Paket oluştur
python setup.py sdist bdist_wheel

##Lisans
MIT