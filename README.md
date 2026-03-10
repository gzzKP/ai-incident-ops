# AI Incident Ops

This repository contains a Python-based system for processing and analyzing AI incident data. It includes utilities for dataset generation, pipeline execution, database management, and supervised checks to assist in incident classification and summarization.

## Structure

- `generate_dataset.py` - Script to generate datasets.
- `run_pipeline.py` - Main pipeline orchestration script.
- `test_ollama.py` - Tests for model interactions (likely using Ollama).
- `agents/` - Contains modules for classification, root cause analysis, and summarization.
- `dashboard/` - Streamlit-based application for viewing/searching incidents.
- `data/` - Holds sample data such as `incidents.csv`.
- `database/` - Database utilities (`db.py`).
- `supervision/` - Checks for confidence, hallucination, and JSON validation.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate   # Windows
   source venv/bin/activate    # macOS/Linux
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Populate `data/` and configure any necessary API keys.

## Usage

- Run the pipeline: `python run_pipeline.py`
- Start the dashboard: `streamlit run dashboard/app.py`
- Generate dataset: `python generate_dataset.py`

## Contributing

Feel free to open issues or pull requests.

## License

Specify your license here (e.g., MIT).
