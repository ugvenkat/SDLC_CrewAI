"""
Setup configuration for SDLC CrewAI Pipeline
"""
from setuptools import setup, find_packages

setup(
    name="sdlc-crewai-pipeline",
    version="1.0.0",
    description="Enterprise SDLC Pipeline using CrewAI and Anthropic Claude",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "crewai>=0.80.0",
        "crewai-tools>=0.17.0",
        "anthropic>=0.40.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.0.0",
        "pyyaml>=6.0.1",
        "pandas>=2.0.0",
        "jinja2>=3.1.2",
        "requests>=2.31.0",
        "rich>=13.7.0",
        "loguru>=0.7.2",
        "httpx>=0.27.0",
        "tenacity>=8.2.3",
    ],
    entry_points={
        "console_scripts": [
            "sdlc-pipeline=main:main",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
