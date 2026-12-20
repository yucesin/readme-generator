BT = chr(96) * 3

content = f"""# README Generator

{BT}![Python](https://img.shields.io/badge/Python-0.1.0-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20Mac-lightgray){BT}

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

{BT}bash
pip install yucesin-readme-gen
{BT}

### Gelistirme Kurulumu (Kaynak Koddan)

{BT}bash
git clone https://github.com/yucesin/readme-generator.git
cd readme-generator
pip install -r requirements.txt
{BT}

## Kullanim

Herhangi bir proje klasorune gidin:

{BT}bash
cd benim-projem
readme-gen
{BT}

Veya:

{BT}bash
python -m readme_generator.cli
{BT}

Program klasordeki dosyalari tarar ve otomatik olarak README.md dosyasi olusturur.

## Gelistirme

{BT}bash
# Bagimliliklari kur
pip install click jinja2 pytest

# Testleri calistir
python -m pytest -v

# Paket olustur
python setup.py sdist bdist_wheel
{BT}

## Lisans

MIT
"""

with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
print("README.md guncellendi!")