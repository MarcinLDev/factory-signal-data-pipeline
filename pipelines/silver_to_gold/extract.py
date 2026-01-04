import pandas as pd

def extract_raw_data(path: str) -> pd.DataFrame:
    """
    Extract raw signal data from CSV.
    """
    df = pd.read_csv(path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return df