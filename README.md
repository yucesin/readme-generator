# README Generator

![Tests](https://github.com/yucesin/readme-generator/actions/workflows/test.yml/badge.svg) ![Python](https://img.shields.io/badge/Python-0.1.0-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20Mac-lightgray)

Proje klasorunu tarayip otomatik README.md olusturan Python CLI araci.

## Ozellikler

- 14 programlama dilini otomatik algilar (Python, JavaScript, TypeScript, Rust, Go, Java, C#, Ruby, PHP, Swift, Kotlin, Dart, C++, Elixir)
- Kutuphanelere ve dosya isimlerine bakarak **otomatik ozellik cikarimi** yapar
- Dinamik badge uretimi (Python surumu, lisans, platform)
- Git entegrasyonu ile otomatik GitHub linki
- Dosya yapisini agac seklinde gosterir
- Kurulum ve calistirma komutlarini dile gore ekler
- Jinja2 sablon motoru ile dinamik icerik uretir
- pytest ile 18 birim testi

## Kurulum

```bash
pip install yucesin-readme-gen
```

### Gelistirme Kurulumu (Kaynak Koddan)

```bash
git clone https://github.com/yucesin/readme-generator.git
cd readme-generator
pip install -r requirements.txt
```

## Kullanim

Herhangi bir proje klasorune gidin:

```bash
cd benim-projem
readme-gen
```

Veya:

```bash
python -m readme_generator.cli
```

Program klasordeki dosyalari tarar ve otomatik olarak README.md dosyasi olusturur.

## Gelistirme

```bash
# Bagimliliklari kur
pip install click jinja2 pytest

# Testleri calistir
python -m pytest -v

# Paket olustur
python setup.py sdist bdist_wheel
```

## Lisans

MIT
