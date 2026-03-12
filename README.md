# AI Incident Ops

A lightweight Python application demonstrating how a simple data processing
pipeline can leverage large language models to classify, explain, and
summarize industrial incident reports. The system is designed to be
extensible; future iterations will push data into Azure Data Lake and
orchestrate jobs with Data Factory.

---

## 🚀 Features

- Synthetic dataset generator (`generate_dataset.py`).
- Multi-step pipeline that:
  1. classifies incident type
  2. extracts a probable root cause
  3. produces a management‑friendly summary
- SQLite-backed persistence and a Streamlit dashboard for visualization.
- Rudimentary supervision checks (JSON validation, hallucination detection,
  confidence thresholds).
- Configurable via environment variables or `config.py`.
- Test suite with pytest; CI workflow included.

## 📁 Project Structure

```
ai-incident-ops/
├── agents/              # LLM prompt wrappers
├── azure/               # stubs for future Azure integration
├── database/            # SQLite helper
├── dashboard/           # Streamlit application
├── supervision/         # output validation utilities
├── tests/               # pytest test cases
├── config.py            # central configuration
├── generate_dataset.py  # dataset generator script
├── run_pipeline.py      # pipeline entrypoint
├── requirements.txt
├── requirements-dev.txt
├── setup.py             # installable package
└── README.md
```

## 🛠️ Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # for development/test tools
   ```
3. (Optional) Copy `.env.example` to `.env` and adjust configuration values
   such as `DATA_FILE`, `DB_FILE`, `LLM_MODEL`, etc.

## 🎯 Usage

Generate sample data:
```bash
python generate_dataset.py --count 500 --output data/incidents.csv
```

Run the processing pipeline:
```bash
python run_pipeline.py --data data/incidents.csv --db incidents.db
```

View results in the dashboard:
```bash
streamlit run dashboard/app.py
```

The command-line scripts expose `--limit`, `--quiet` and other flags; use
`-h` for details.


## 🧪 Testing

The repository includes a modest pytest-based test suite. Run it with:
```bash
pytest
```
A GitHub Actions workflow automatically executes the tests on every push or
pull request to `main`.

## 📦 Packaging

Install the project as a package to get the console scripts:
```bash
pip install -e .
```

## 🗺️ Architecture & Future Roadmap

Currently the pipeline reads CSV files from the `data/` directory and
writes results to a local SQLite database.  To make this project portfolio
ready, an architectural vision has been sketched:

1. **Data Lake Storage** – incoming incident records will be landed in a
   dedicated Azure Data Lake container.  The `azure/data_lake.py` skeleton
   shows where that code will live once the Azure SDK is added.
2. **Data Factory orchestration** – the processing steps will be wrapped in
   a Data Factory pipeline enabling scheduled or event‑driven executions.
   The `azure/data_factory.py` module is a placeholder for future helper
   classes.
3. **Monitoring & Alerting** – metrics collected during the pipeline (e.g.
   hallucination rate) will feed into dashboards and may raise alerts when
   thresholds are breached.
4. **Deployment** – containerization and CI/CD pipelines will be added so
   that the system can run both locally and in Azure.

> ⚠️ *All Azure-related functionality is currently stubbed; installing the
> extra dependencies (`pip install -e '.[azure]'`) will pull in the
> required SDKs when you're ready to implement them.*

## Contributing

Contributions are welcome! Open an issue to discuss ideas or submit a pull
request. Code should follow the style enforced by `flake8` and `black`, and
new features must be accompanied by tests.

## 📝 License

This project is licensed under the MIT License. See `LICENSE` for details.

