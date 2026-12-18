from pathlib import Path

def detect_project_language(project_path):
    path = Path(project_path)
    indicators = {
        'Python': ['requirements.txt', 'setup.py', 'pyproject.toml'],
        'JavaScript': ['package.json'],
        'TypeScript': ['tsconfig.json'],
        'Rust': ['Cargo.toml'],
        'Go': ['go.mod'],
        'Java': ['pom.xml'],
        'C#': ['.sln'],
        'Ruby': ['Gemfile'],
        'PHP': ['composer.json'],
        'Swift': ['Package.swift'],
        'Kotlin': ['build.gradle.kts'],
        'Dart': ['pubspec.yaml'],
        'C++': ['CMakeLists.txt'],
        'Elixir': ['mix.exs'],
    }
    for lang, files in indicators.items():
        for file in files:
            if (path / file).exists():
                return lang
    return 'Unknown'

def get_file_tree(project_path, max_depth=2):
    path = Path(project_path)
    tree = [path.name]
    def build(current, prefix="", depth=0):
        if depth > max_depth:
            return
        items = sorted([i for i in current.iterdir()
                        if not i.name.startswith('.')
                        and i.name not in ['node_modules', '__pycache__', '.git']])
        for idx, item in enumerate(items):
            is_last = idx == len(items) - 1
            connector = "- " if is_last else "|- "
            tree.append(prefix + connector + item.name)
            if item.is_dir():
                build(item, prefix + ("    " if is_last else "|   "), depth + 1)
    build(path)
    return '\n'.join(tree)

def get_installation_command(lang):
    return {
        'Python': 'pip install -r requirements.txt',
        'JavaScript': 'npm install',
        'TypeScript': 'npm install',
        'Rust': 'cargo build',
        'Go': 'go mod download',
        'Java': 'mvn install',
        'C#': 'dotnet restore',
        'Ruby': 'bundle install',
        'PHP': 'composer install',
        'Swift': 'swift build',
        'Kotlin': 'gradle build',
        'Dart': 'dart pub get',
        'C++': 'cmake . && make',
        'Elixir': 'mix deps.get',
    }.get(lang, 'kurulum komutu yok')

def get_run_command(lang):
    return {
        'Python': 'python main.py',
        'JavaScript': 'npm start',
        'TypeScript': 'npm start',
        'Rust': 'cargo run',
        'Go': 'go run main.go',
        'Java': 'mvn exec:java',
        'C#': 'dotnet run',
        'Ruby': 'ruby main.rb',
        'PHP': 'php index.php',
        'Swift': 'swift run',
        'Kotlin': 'gradle run',
        'Dart': 'dart run',
        'C++': './main',
        'Elixir': 'mix run',
    }.get(lang, 'calistirma komutu yok')


# ========== OTOMATIK OZELLIK CIKARMA ==========

LIBRARY_FEATURES = {
    'flask': 'Web API (Flask)',
    'django': 'Web Framework (Django)',
    'fastapi': 'Asenkron API (FastAPI)',
    'sqlalchemy': 'Veritabani Yonetimi (SQLAlchemy)',
    'requests': 'HTTP Istekleri',
    'pytest': 'Birim Testleri (pytest)',
    'numpy': 'Sayisal Hesaplama (NumPy)',
    'pandas': 'Veri Analizi (Pandas)',
    'matplotlib': 'Veri Gorsellestirme (Matplotlib)',
    'tensorflow': 'Makine Ogrenmesi (TensorFlow)',
    'torch': 'Derin Ogrenme (PyTorch)',
    'scikit-learn': 'Makine Ogrenmesi (scikit-learn)',
    'celery': 'Gorev Kuyrugu (Celery)',
    'redis': 'Oncellekleme (Redis)',
    'boto3': 'AWS Entegrasyonu',
    'docker': 'Konteynerlestirme (Docker)',
    'express': 'Web API (Express.js)',
    'react': 'Frontend Framework (React)',
    'vue': 'Frontend Framework (Vue.js)',
    'angular': 'Frontend Framework (Angular)',
    'next': 'Full-stack Framework (Next.js)',
    'mongoose': 'MongoDB ODM (Mongoose)',
    'jest': 'Birim Testleri (Jest)',
    'webpack': 'Modul Paketleme (Webpack)',
    'tailwindcss': 'CSS Framework (Tailwind)',
    'bootstrap': 'CSS Framework (Bootstrap)',
    'axios': 'HTTP Istemcisi (Axios)',
    'lodash': 'Yardimci Fonksiyonlar (Lodash)',
    'moment': 'Tarih Islemleri (Moment.js)',
}

FILE_FEATURES = {
    'test_': 'Birim Testleri',
    'tests': 'Test Dosyalari',
    'models': 'Veri Modelleri',
    'routes': 'API Endpoint\'leri',
    'controllers': 'Kontrol Katmani',
    'views': 'Gorunum Katmani',
    'utils': 'Yardimci Fonksiyonlar',
    'config': 'Yapilandirma Dosyalari',
    'auth': 'Kimlik Dogrulama',
    'middleware': 'Ara Katman (Middleware)',
    'services': 'Servis Katmani',
    'database': 'Veritabani Islemleri',
    'api': 'API Katmani',
    'cli': 'Komut Satiri Arayuzu',
    'main': 'Ana Uygulama',
}

def detect_features(project_path, lang):
    path = Path(project_path)
    features = set()
    requirements_files = {
        'Python': ['requirements.txt'],
        'JavaScript': ['package.json'],
        'TypeScript': ['package.json'],
    }
    req_files = requirements_files.get(lang, [])
    for req_file in req_files:
        req_path = path / req_file
        if req_path.exists():
            content = req_path.read_text(encoding='utf-8').lower()
            for lib, feature in LIBRARY_FEATURES.items():
                if lib in content:
                    features.add(feature)
    for item in path.rglob('*'):
        if item.is_file():
            name_lower = item.name.lower()
            for pattern, feature in FILE_FEATURES.items():
                if pattern in name_lower:
                    features.add(feature)
    return sorted(list(features))


# ========== BADGE SISTEMI ==========

BADGE_COLORS = {
    'Python': 'blue',
    'JavaScript': 'yellow',
    'TypeScript': 'blue',
    'Rust': 'orange',
    'Go': 'cyan',
    'Java': 'red',
    'C#': 'purple',
    'Ruby': 'red',
    'PHP': 'indigo',
    'Swift': 'orange',
    'Kotlin': 'purple',
    'Dart': 'cyan',
    'C++': 'blue',
    'Elixir': 'purple',
    'Unknown': 'gray',
}

def get_badges(lang, version='0.1.0'):
    color = BADGE_COLORS.get(lang, 'gray')
    badges = []
    badges.append(f"![Python](https://img.shields.io/badge/{lang}-{version}-{color})")
    badges.append("![License](https://img.shields.io/badge/License-MIT-green)")
    badges.append("![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20Mac-lightgray)")
    return " ".join(badges)


# ========== GIT ENTEGRASYONU ==========

import re

def get_git_info(project_path):
    try:
        import subprocess
        result = subprocess.run(
            ['git', 'config', '--get', 'remote.origin.url'],
            capture_output=True, text=True, cwd=project_path
        )
        if result.returncode == 0 and result.stdout.strip():
            url = result.stdout.strip()
            # Kullanici adi ve repo adini cikar
            match = re.search(r'github\.com[:/]([^/]+)/([^/.]+)', url)
            if match:
                username = match.group(1)
                repo = match.group(2)
                return {
                    'url': url.replace('.git', ''),
                    'username': username,
                    'repo': repo
                }
    except Exception:
        pass
    return None
