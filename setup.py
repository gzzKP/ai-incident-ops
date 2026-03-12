from setuptools import setup, find_packages

setup(
    name="ai-incident-ops",
    version="0.1.0",
    description="Pipeline for analyzing industrial incidents with LLMs",
    packages=find_packages(exclude=["tests*", "__pycache__"]),
    install_requires=[
        "openai>=0.34.0",
        "ollama>=0.1.0",
        "pandas>=1.5.0",
        "streamlit>=1.22.0",
        "sqlite-utils>=3.0",
        "scikit-learn>=1.2.0",
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-mock",
            "flake8",
            "black",
            "mypy",
        ],
        "azure": [
            "azure-mgmt-datafactory",  # placeholder for future use
            "azure-storage-blob",
        ],
    },
    entry_points={
        "console_scripts": [
            "run-pipeline=ai_incident_ops.run_pipeline:main",
            "generate-dataset=ai_incident_ops.generate_dataset:main",
        ]
    },
)
