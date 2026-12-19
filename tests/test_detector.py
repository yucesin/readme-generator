import pytest
import tempfile
import os
from pathlib import Path
from readme_generator.detector import (
    detect_project_language,
    get_installation_command,
    get_run_command,
    detect_features,
    get_file_tree
)

@pytest.fixture
def python_project(tmp_path):
    (tmp_path / 'requirements.txt').write_text('flask==3.0.0\nrequests==2.31.0')
    (tmp_path / 'main.py').write_text('print("hello")')
    return tmp_path

@pytest.fixture
def js_project(tmp_path):
    (tmp_path / 'package.json').write_text('{"name": "test"}')
    (tmp_path / 'index.js').write_text('console.log("hello")')
    return tmp_path

@pytest.fixture
def unknown_project(tmp_path):
    (tmp_path / 'random.txt').write_text('nothing')
    return tmp_path

class TestDetectLanguage:
    def test_detect_python(self, python_project):
        assert detect_project_language(str(python_project)) == 'Python'

    def test_detect_javascript(self, js_project):
        assert detect_project_language(str(js_project)) == 'JavaScript'

    def test_detect_unknown(self, unknown_project):
        assert detect_project_language(str(unknown_project)) == 'Unknown'

class TestCommands:
    def test_python_install(self):
        assert get_installation_command('Python') == 'pip install -r requirements.txt'

    def test_js_install(self):
        assert get_installation_command('JavaScript') == 'npm install'

    def test_python_run(self):
        assert get_run_command('Python') == 'python main.py'

    def test_js_run(self):
        assert get_run_command('JavaScript') == 'npm start'

    def test_unknown_install(self):
        assert get_installation_command('Unknown') == 'kurulum komutu yok'

class TestFeatures:
    def test_detect_flask(self, python_project):
        features = detect_features(str(python_project), 'Python')
        assert any('Flask' in f for f in features)

    def test_detect_requests(self, python_project):
        features = detect_features(str(python_project), 'Python')
        assert any('HTTP' in f for f in features)

    def test_detect_main_file(self, python_project):
        features = detect_features(str(python_project), 'Python')
        assert any('Ana Uygulama' in f for f in features)

class TestFileTree:
    def test_basic_tree(self, python_project):
        tree = get_file_tree(str(python_project))
        assert 'requirements.txt' in tree
        assert 'main.py' in tree

    def test_tree_includes_project_name(self, python_project):
        tree = get_file_tree(str(python_project))
        assert python_project.name in tree
