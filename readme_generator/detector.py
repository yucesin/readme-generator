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
    }.get(lang, 'calistirma komutu yok')
