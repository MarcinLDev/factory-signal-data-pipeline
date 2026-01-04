from airflow import DAG
from airflow.decorators import task
from datetime import datetime

from pipelines.silver_to_gold.extract import extract_raw_data
from pipelines.silver_to_gold.transform import transform_signals
from pipelines.silver_to_gold.load import load_gold

RAW_PATH = "data/raw/storagemodule.csv"
GOLD_PATH = "data/gold/storagemodule_kpi.parquet"

with DAG(
    dag_id="storagemodule_signal_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=["batch", "signals", "silver", "gold"],
) as dag:

    @task
    def extract():
        return extract_raw_data(RAW_PATH)

    @task
    def transform(df):
        return transform_signals(df)

    @task
    def load(df):
        load_gold(df, GOLD_PATH)

    load(transform(extract()))