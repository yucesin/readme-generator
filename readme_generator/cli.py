import click
from .generator import generate_readme

@click.command()
@click.option('--interactive', '-i', is_flag=True, help='Interaktif mod: sorular sorarak README olusturur')
@click.option('--output', '-o', default='README.md', help='Cikti dosyasi (varsayilan: README.md)')
@click.option('--version', '-v', is_flag=True, help='Surum bilgisini gosterir')
def main(interactive, output, version):
    if version:
        click.echo('yucesin-readme-gen 0.2.0')
        return
    
    if interactive:
        click.echo('')
        click.echo('README Generator - Interaktif Mod')
        click.echo('=' * 40)
        click.echo('')
        
        description = click.prompt('Proje aciklamasi (kisa)', default='')
        author = click.prompt('Yazar adiniz', default='')
        email = click.prompt('Email adresiniz', default='')
        
        click.echo('')
        click.echo('Lisans secimi:')
        click.echo('  1. MIT')
        click.echo('  2. Apache-2.0')
        click.echo('  3. GPL-3.0')
        license_choice = click.prompt('Seciminiz', default='1', type=click.Choice(['1', '2', '3']))
        license_map = {'1': 'MIT', '2': 'Apache-2.0', '3': 'GPL-3.0'}
        license_name = license_map[license_choice]
        
        click.echo('')
        click.echo('Eklemek istediginiz ozellikleri virgulle ayirarak yazin (bos birakabilirsiniz):')
        features_input = click.prompt('Ozellikler', default='')
        extra_features = [f.strip() for f in features_input.split(',') if f.strip()] if features_input else []
        
        github_user = click.prompt('GitHub kullanici adiniz', default='')
        repo_url = click.prompt('Repo URL (bos birakirsaniz otomatik bulunur)', default='')
        
        interactive_data = {
            'description': description,
            'author': author,
            'email': email,
            'license': license_name,
            'extra_features': extra_features,
            'github_user': github_user,
            'repo_url': repo_url,
        }
    else:
        interactive_data = None
    
    generate_readme('.', output_file=output, interactive_data=interactive_data)
    click.echo('')
    click.echo('Basarili!')

if __name__ == "__main__":
    main()
