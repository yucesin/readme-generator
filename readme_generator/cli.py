import click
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
