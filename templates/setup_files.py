import os

os.makedirs('readme_generator', exist_ok=True)
os.makedirs('templates', exist_ok=True)

# 1. __init__.py
with open('readme_generator/__init__.py', 'w', encoding='utf-8') as f:
    f.write("__version__ = '0.1.0'\n")
print("✓ __init__.py")

# 2. detector.py
with open('readme_generator/detector.py', 'w', encoding='utf-8') as f:
    f.write("""from pathlib import Path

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
            connector = "\\- " if is_last else "|- "            tree.append(prefix + connector + item.name)
            if item.is_dir():
                build(item, prefix + ("    " if is_last else "|   "), depth + 1)    build(path)
    return '\\n'.join(tree)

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
""")
print("✓ detector.py")

# 3. generator.py
with open('readme_generator/generator.py', 'w', encoding='utf-8') as f:
    f.write("""from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from .detector import (
    detect_project_language, get_file_tree,
    get_installation_command, get_run_command
)

def generate_readme(project_path, output_file='README.md'):
    path = Path(project_path)
    language = detect_project_language(project_path)
    template_dir = Path(__file__).parent.parent / 'templates'
    env = Environment(loader=FileSystemLoader(str(template_dir)))
    template = env.get_template('README.md.j2')
    content = template.render(
        project_name=path.name,
        language=language,
        file_tree=get_file_tree(project_path),
        install_cmd=get_installation_command(language),
        run_cmd=get_run_command(language)
    )
    (path / output_file).write_text(content, encoding='utf-8')
    print("README olusturuldu: " + str(path / output_file))
""")
print("✓ generator.py")

# 4. cli.py
with open('readme_generator/cli.py', 'w', encoding='utf-8') as f:
    f.write("""import click
from .generator import generate_readme

@click.command()
@click.argument('project_path', default='.', type=click.Path(exists=True))
@click.option('--output', '-o', default='README.md')
def main(project_path, output):
    click.echo("Proje taraniyor: " + project_path)
    try:
        generate_readme(project_path, output)
        click.secho("Basarili!", fg='green', bold=True)
    except Exception as e:
        click.secho("Hata: " + str(e), fg='red', bold=True)
        raise click.Abort()

if __name__ == '__main__':
    main()
""")
print("✓ cli.py")

# 5. README.md.j2 (BU SEFER ``` YOK!)
with open('templates/README.md.j2', 'w', encoding='utf-8') as f:
    f.write("# {{ project_name }}\n\n")
    f.write("{{ project_name }} otomatik olusturulmus README.\n\n")
    f.write("## Ozellikler\n")
    f.write("- Ozellik 1\n")
    f.write("- Ozellik 2\n")
    f.write("- Ozellik 3\n\n")
    f.write("## Kurulum\n\n")
    f.write("    {{ install_cmd }}\n\n")
    f.write("## Kullanim\n\n")
    f.write("    {{ run_cmd }}\n\n")
    f.write("## Proje Yapisi\n\n")
    f.write("    {{ file_tree }}\n\n")
    f.write("## Teknolojiler\n\n")
    f.write("- Dil: {{ language }}\n\n")
    f.write("## Lisans\n\n")
    f.write("MIT\n")
print("✓ README.md.j2")

# 6. requirements.txt
with open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write("click>=8.0.0\njinja2>=3.0.0\n")
print("✓ requirements.txt")

# 7. setup.py
with open('setup.py', 'w', encoding='utf-8') as f:
    f.write("""from setuptools import setup, find_packages

setup(
    name="readme-generator",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    package_data={'': ['templates/*.j2']},
    install_requires=['click>=8.0.0', 'jinja2>=3.0.0'],
    entry_points={'console_scripts': ['readme-gen=readme_generator.cli:main']},
)
""")
print("✓ setup.py")

print("\nTUM DOSYALAR OLUSTURULDU!")