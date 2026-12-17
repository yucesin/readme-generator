from setuptools import setup, find_packages

setup(
    name="readme-generator",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    package_data={'': ['templates/*.j2']},
    install_requires=['click>=8.0.0', 'jinja2>=3.0.0'],
    entry_points={'console_scripts': ['readme-gen=readme_generator.cli:main']},
)
