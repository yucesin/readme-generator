import os

# 1. .github/workflows klasoru olustur
os.makedirs('.github/workflows', exist_ok=True)

# 2. test.yml dosyasini yaz
with open('.github/workflows/test.yml', 'w', encoding='utf-8') as f:
    f.write("""name: Tests

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ['3.8', '3.9', '3.10', '3.11', '3.12']

    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python ${{ '{{' }} matrix.python-version {{ '}}' }}
      uses: actions/setup-python@v5
      with:
        python-version: ${{ '{{' }} matrix.python-version {{ '}}' }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install pytest
        pip install -e .
    
    - name: Run tests
      run: |
        python -m pytest -v
""")
print(".github/workflows/test.yml olusturuldu")

# 3. README.md'ye CI badge ekle
readme = open('README.md', 'r', encoding='utf-8').read()

# Badge satirini bul ve CI badge ekle
old_badge = '![Python](https://img.shields.io/badge/Python-0.1.0-blue)'
new_badge = '![Tests](https://github.com/yucesin/readme-generator/actions/workflows/test.yml/badge.svg) ![Python](https://img.shields.io/badge/Python-0.1.0-blue)'

readme = readme.replace(old_badge, new_badge)

open('README.md', 'w', encoding='utf-8').write(readme)
print("README.md'ye CI badge eklendi")

print("\nTAMAMLANDI! Simdi push et.")