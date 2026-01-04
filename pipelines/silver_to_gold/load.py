import pandas as pd
from pathlib import Path

def load_gold(df: pd.DataFrame, output_path: str):
    """
    Load transformed data into analytics-ready Parquet.
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(output_path, index=False)