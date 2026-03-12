import os
from pathlib import Path

from dotenv import load_dotenv

# load .env file if present
load_dotenv()

# data paths
DATA_FILE: Path = Path(os.getenv("DATA_FILE", "data/incidents.csv"))
DB_FILE: Path = Path(os.getenv("DB_FILE", "incidents.db"))

# pipeline options
PIPELINE_LIMIT: int = int(os.getenv("PIPELINE_LIMIT", "0"))  # 0 = no limit

# model configuration
LLM_MODEL: str = os.getenv("LLM_MODEL", "llama3")
