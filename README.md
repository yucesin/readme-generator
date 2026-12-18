# README Generator

Proje klasorunu tarayip otomatik README.md olusturan Python CLI araci.

## Ozellikler

- Proje dilini otomatik algilar (Python, JavaScript, TypeScript, Rust, Go, Java, C#, Ruby, PHP)
- Kutuphanelere ve dosya isimlerine bakarak **otomatik ozellik cikarimi** yapar
- Dosya yapisini agac seklinde gosterir
- Kurulum ve calistirma komutlarini dile gore ekler
- Jinja2 sablon motoru ile dinamik icerik uretir

## Kurulum

```bash
pip install -e .
```

## Kullanim

Herhangi bir proje klasorune gidin, ardindan README olusturun:

```bash
cd benim-projem
python -m readme_generator.cli
```

Kurulum sonrasi kisayol komutu da kullanabilirsiniz:

```bash
readme-gen
```

Program klasordeki dosyalari tarar ve otomatik olarak README.md dosyasi olusturur.

## Gelistirme

```bash
# Bagimliliklari kur
pip install click jinja2

# Paket olustur
python setup.py sdist bdist_wheel
```

## Lisans

MIT
