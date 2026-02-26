from pathlib import Path

# Base data directory
DATA_DIR = Path("data")

# Raw datasets
RAW_DATA_DIR = DATA_DIR / "raw"
DATASET_V1_PATH = RAW_DATA_DIR / "assistai_tickets_v1.csv"
DATASET_V2_DRIFT_PATH = RAW_DATA_DIR / "assistai_tickets_v2_drift.csv"

# Synthetic data
SYNTHETIC_DATA_DIR = DATA_DIR / "synthetic"
SYNTHETIC_OUTPUT_PATH = SYNTHETIC_DATA_DIR / "synthetic_tickets.csv"

# Inference limits
DEFAULT_INFERENCE_LIMIT = 30
