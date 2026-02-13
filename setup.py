"""
AMD Battery Life Diagnostic Tool - Setup Script
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding='utf-8') if readme_file.exists() else ""

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    requirements = requirements_file.read_text().splitlines()
    requirements = [r.strip() for r in requirements if r.strip() and not r.startswith('#')]

setup(
    name="amd-battery-diagnostic",
    version="2.9.0",
    author="AMD Corporation",
    author_email="support@amd.com",
    description="Comprehensive battery life diagnostic tool for AMD-powered systems",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/amd/battery-diagnostic-tool",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "Topic :: System :: Hardware",
        "Topic :: System :: Monitoring",
        "License :: Other/Proprietary License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: Microsoft :: Windows",
        "Environment :: Web Environment",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    extras_require={
        'dev': [
            'pytest>=7.4.3',
            'pytest-cov>=4.1.0',
            'black>=23.12.0',
            'flake8>=6.1.0',
            'mypy>=1.7.0',
        ],
    },
    entry_points={
        'console_scripts': [
            'amd-battery-tool=app:main',
        ],
    },
    include_package_data=True,
    package_data={
        '': ['*.json', '*.yaml', '*.html', '*.css', '*.js'],
    },
    zip_safe=False,
    keywords=['AMD', 'Ryzen', 'battery', 'power', 'diagnostic', 'monitoring'],
    project_urls={
        'Bug Reports': 'https://github.com/amd/battery-diagnostic-tool/issues',
        'Source': 'https://github.com/amd/battery-diagnostic-tool',
        'Documentation': 'https://github.com/amd/battery-diagnostic-tool/wiki',
    },
)
