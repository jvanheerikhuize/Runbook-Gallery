"""
Setup script for Runbook Gallery
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="runbook-gallery",
    version="1.0.0",
    author="Jerry van Heerikhuize",
    author_email="jerry@example.com",
    description="A gallery system for maintaining executable runbooks",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/example/runbook-gallery",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.11",
    install_requires=[
        "fastapi==0.104.1",
        "uvicorn[standard]==0.24.0",
        "sqlalchemy==2.0.23",
        "psycopg2-binary==2.9.9",
        "pydantic==2.5.3",
        "pydantic-settings==2.1.0",
        "python-jose[cryptography]==3.3.0",
        "passlib[bcrypt]==1.7.4",
    ],
    extras_require={
        "dev": [
            "pytest==7.4.3",
            "pytest-cov==4.1.0",
            "flake8==6.1.0",
            "black==23.12.1",
            "mkdocs==1.5.3",
            "mkdocs-material==9.5.16",
        ],
    },
    entry_points={
        "console_scripts": [
            "runbook-gallery=app.main:main",
        ],
    },
)
