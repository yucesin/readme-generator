from setuptools import setup, find_packages
from pathlib import Path

this_dir = Path(__file__).parent
long_desc = (this_dir / "README.md").read_text(encoding="utf-8")

setup(
    name="yucesin-readme-gen",
    version="0.1.0",
    author="yucesin",
    author_email="turkkusu3101@gmail.com",
    description="Proje klasorunu tarayip otomatik README.md olusturan Python CLI araci",
    long_description=long_desc,
    long_description_content_type="text/markdown",
    url="https://github.com/yucesin/readme-generator",
    project_urls={
        "Bug Tracker": "https://github.com/yucesin/readme-generator/issues",
    },
    packages=find_packages(),
    include_package_data=True,
    package_data={"readme_generator": ["templates/*"]},
    install_requires=["click>=8.0.0", "jinja2>=3.0.0"],
    entry_points={
        "console_scripts": [
            "readme-gen=readme_generator.cli:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Documentation",
    ],
    python_requires=">=3.8",
)
