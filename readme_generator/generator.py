from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from .detector import (
    detect_project_language, get_file_tree,
    get_installation_command, get_run_command, detect_features, get_badges, get_git_info
)

def generate_readme(project_path, output_file='README.md'):
    path = Path(project_path)
    language = detect_project_language(project_path)
    template_dir = Path(__file__).parent.parent / 'templates'
    env = Environment(loader=FileSystemLoader(str(template_dir)))
    template = env.get_template('README.md.j2')
    features = detect_features(project_path, language)
    badges = get_badges(language)
    git_info = get_git_info(project_path)
    content = template.render(
        project_name=path.name,
        language=language,
        file_tree=get_file_tree(project_path),
        install_cmd=get_installation_command(language),
        run_cmd=get_run_command(language),
        features=features,
        badges=badges,
        git_info=git_info
    )
    (path / output_file).write_text(content, encoding='utf-8')
    print('README olusturuldu: ' + str(path / output_file))
