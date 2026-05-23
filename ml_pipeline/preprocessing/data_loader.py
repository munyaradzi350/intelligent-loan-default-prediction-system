from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DATA_PATH = BASE_DIR / "data" / "raw"
PROCESSED_DATA_PATH = BASE_DIR / "data" / "processed"


def load_raw_data(filename):

    file_path = RAW_DATA_PATH / filename

    if not file_path.exists():
        raise FileNotFoundError(f"{filename} not found")

    return pd.read_csv(file_path)


def save_processed_data(df, filename):

    output_path = PROCESSED_DATA_PATH / filename

    df.to_csv(output_path, index=False)

    print(f"Saved processed data to: {output_path}")