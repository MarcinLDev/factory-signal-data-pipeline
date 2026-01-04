import pandas as pd

def transform_signals(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and aggregate signal data into KPI-ready format.
    """
    # example binary signal column
    signal_cols = [c for c in df.columns if c.endswith("_xSignal")]

    df["active_signals"] = df[signal_cols].sum(axis=1)

    df = df.set_index("timestamp").resample("5min").agg(
        active_signals=("active_signals", "mean")
    )

    df = df.reset_index()
    return df