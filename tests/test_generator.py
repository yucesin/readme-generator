import pytest
import tempfile
from pathlib import Path
from readme_generator.generator import generate_readme

@pytest.fixture
def sample_project(tmp_path):
    (tmp_path / 'requirements.txt').write_text('flask==3.0.0')
    (tmp_path / 'main.py').write_text('print("hello")')
    return tmp_path

class TestGenerateReadme:
    def test_creates_readme(self, sample_project):
        generate_readme(str(sample_project), 'README.md')
        readme_path = sample_project / 'README.md'
        assert readme_path.exists()

    def test_readme_has_project_name(self, sample_project):
        generate_readme(str(sample_project), 'README.md')
        content = (sample_project / 'README.md').read_text()
        assert sample_project.name in content

    def test_readme_has_python(self, sample_project):
        generate_readme(str(sample_project), 'README.md')
        content = (sample_project / 'README.md').read_text()
        assert 'Python' in content

    def test_readme_has_install_command(self, sample_project):
        generate_readme(str(sample_project), 'README.md')
        content = (sample_project / 'README.md').read_text()
        assert 'pip install' in content

    def test_readme_has_badges(self, sample_project):
        generate_readme(str(sample_project), 'README.md')
        content = (sample_project / 'README.md').read_text()
        assert 'shields.io' in content
