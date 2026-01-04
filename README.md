# Factory Signal Data Pipeline

This repository contains a **public Data Engineering showcase** demonstrating
batch processing of factory signal time-series data using Apache Airflow.

The project focuses on **data transformation and aggregation** rather than
machine learning or visualization.

---

##  Problem

Manufacturing systems generate large volumes of **raw time-series signals**
from machines and sensors.  
These signals require:

- cleaning and normalization
- time-based aggregation
- transformation into analytics-ready datasets
- reliable and repeatable batch processing

---

##  Solution Overview

The solution is a **batch data pipeline** that processes raw factory signals and
produces aggregated KPIs suitable for analytical workloads.

Pipeline responsibilities:
1. Read raw CSV signal data (Bronze layer)
2. Clean and resample time-series data
3. Compute basic operational KPIs
4. Store results in Parquet format (Gold layer)

---

##  Architecture

```md

Raw CSV (factory signals)
|
v
[ Airflow DAG ]
|
|-- extract raw data
|-- transform & resample
|-- KPI aggregation
|
v
Parquet (analytics-ready data)

```

##  Pipeline Details

### Storagemodule Signal Pipeline

**Purpose**  
Transform raw storage module signal data into aggregated KPIs.

**Input**
- CSV file containing binary machine signals
- Treated as **Bronze (raw) data**

**Output**
- Parquet file with time-based KPIs
- Treated as **Gold (analytics-ready) data**

**Key Features**
- Batch processing using Apache Airflow
- Time-series resampling and aggregation
- Clear separation of extract / transform / load logic
- Idempotent execution (safe re-runs)

---

##  Technology Stack

- Python
- Apache Airflow (TaskFlow API)
- Pandas
- Parquet (PyArrow)
- Local filesystem (used as S3-like object storage mock)

---

##  Repository Structure

```text
factory-signal-data-pipeline/
├── dags/
│   └── storagemodule_pipeline.py
├── pipelines/
│   └── silver_to_gold/
│       ├── extract.py
│       ├── transform.py
│       └── load.py
├── pyproject.toml
├── requirements.txt
└── README.md
