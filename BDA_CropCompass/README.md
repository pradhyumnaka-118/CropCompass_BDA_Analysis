# CropCompass – Intelligent Crop Price Discovery & Market Recommendation

A Big Data Analytics (BDA) framework designed to ingest, process, and analyze multi-format agricultural market data across Indian APMC Mandis to facilitate price discovery and mitigate market price dispersion.

---

## Project Overview

CropCompass is a Big Data Analytics project that analyzes agricultural mandi price data from India. It demonstrates an end-to-end data pipeline: raw CSV ingestion, data cleaning, multi-format data conversion, Spark-based batch analysis, and MongoDB-style document queries.

The project processes approximately 253,353 cleaned records to identify:

- Average and maximum commodity prices
- High-volume and frequently updated mandis
- State-wise mandi activity
- Commodity price dispersion
- Potential market price differences
- Localized crop and district price patterns

This project is intended as an analytical and academic proof of concept. Its arbitrage and market insights are descriptive and do not account for transportation, storage, taxes, spoilage, or other real-world trading costs.

---

## Main Dataset

[agmarknet_mandi_data.csv](agmarknet_mandi_data.csv) is the primary raw dataset. It contains mandi records with fields for:

- State
- District
- Market name
- Commodity
- Variety
- Grade
- Minimum, maximum, and modal prices
- Price date

The cleaned output is stored in [cleaned_mandi_data.csv](cleaned_mandi_data.csv).

---

## Project Workflow

1. `agmarknet_mandi_data.csv` is loaded as the raw source.
2. `clean_data.py` standardizes columns, fixes numeric types, cleans text values, removes invalid records, and creates the cleaned CSV.
3. `convert_datasets.py` creates CSV, Parquet, JSON, and XML representations of the cleaned data.
4. `cropcompass_analytics.ipynb` loads the Parquet data into PySpark and the JSON documents into MongoDB or an in-memory MongoDB-compatible engine.
5. Aggregation queries calculate commodity summaries, active mandis, price dispersion, state-wise volumes, and localized market comparisons.

---

## File and Folder Summary

### [run_pipeline.py](run_pipeline.py)

The main orchestration script. It runs the preprocessing and multi-format conversion steps in sequence and exits if one of the steps fails.

### [clean_data.py](clean_data.py)

Performs data preprocessing and cleaning:

- Standardizes column names
- Converts price fields to numeric values
- Removes records with missing commodity, market, or modal-price values
- Cleans state, district, commodity, and market text
- Removes invalid modal prices
- Estimates missing minimum and maximum prices
- Writes `cleaned_mandi_data.csv`

### [convert_datasets.py](convert_datasets.py)

Converts the cleaned dataset into four formats in [cropcompass_data/](cropcompass_data):

- `agmarknet_historical_prices.csv` — cleaned historical batch data
- `mandi_analytics.parquet` — columnar data for PySpark analytics
- `farmer_app_reports.json` — document-style data for MongoDB or application use
- `apmc_live_feed.xml` — a simulated XML API-style data feed

### [dataset_info.py](dataset_info.py)

Profiles the raw and cleaned datasets. It reports file sizes, row counts, missing values, data retention, price statistics, state and commodity coverage, top states, top commodities, and generated file sizes.

### [show_multi_formats.py](show_multi_formats.py)

Displays and verifies all four generated data formats. It prints CSV rows, Parquet schema and data, a JSON document sample, and a formatted XML entry.

### [cropcompass_analytics.ipynb](cropcompass_analytics.ipynb)

The main analytics notebook. It includes:

- MongoDB or `mongomock` setup
- JSON document loading
- MongoDB aggregation pipelines
- PySpark session initialization
- Parquet data ingestion
- State-wise record aggregation
- Commodity price-gap analysis
- Active-mandi and localized district-crop queries

### [cropcompass_data/](cropcompass_data)

Contains the project’s generated, multi-format datasets used by the notebook and format-inspection scripts.

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[Raw Agmarknet Dataset 800k+ Rows] -->|clean_data.py| B(Cleaned CSV Dataset)
    
    B -->|convert_datasets.py| C1[Format 1: Historical CSV]
    B -->|convert_datasets.py| C2[Format 2: Columnar Parquet]
    B -->|convert_datasets.py| C3[Format 3: JSON Documents]
    B -->|convert_datasets.py| C4[Format 4: XML REST API Feed]
    
    C2 -->|HDFS / Storage| D1[PySpark Analytical Engine]
    C3 -->|NoSQL Store| D2[MongoDB Database: cropcompass_db]
    
    D1 -->|Batch Aggregation| E1[State Volume & Arbitrage Dispersion Insights]
    D2 -->|Aggregation Pipeline| E2[MAD Mobile App Karnataka Mandi Discovery]
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- PySpark
- MongoDB
- `mongomock`
- Jupyter Notebook
- CSV
- Parquet
- JSON
- XML

---

## Sample Analytical Results

The saved notebook outputs include the following results:

- Karnataka has the largest number of records among the displayed states.
- Uttar Pradesh, Tamil Nadu, Haryana, and Madhya Pradesh also show high record volumes.
- Bangalore is among the most active mandis in the document-based sample.
- Tomato, wheat, onion, and potato show meaningful price dispersion.
- The PySpark analysis identifies onion and wheat as two of the commodities with the largest recorded market gaps.

These findings describe the sample dataset and should not be interpreted as guaranteed market predictions.

---

## Running the Project

Run the preprocessing and conversion pipeline from the project root:

```bash
python3 run_pipeline.py
```

Then display dataset profile information:

```bash
python3 dataset_info.py
```

Inspect the generated formats:

```bash
python3 show_multi_formats.py
```

Finally, open [cropcompass_analytics.ipynb](cropcompass_analytics.ipynb) in Jupyter Notebook or VS Code and run the cells in order.

---

## Project Scope and Limitations

- The XML feed is a simulated static export, not a live external REST API.
- MongoDB automatically falls back to `mongomock` when a local MongoDB server is unavailable.
- The Parquet workflow is currently stored locally rather than on a configured HDFS cluster.
- Missing state values and district values require more robust source-aware handling.
- Price outlier rules should be refined using commodity and state-specific ranges.
- Duplicate records, date quality, and raw-data provenance should be documented more thoroughly.
- The project does not yet include a deployed dashboard or recommendation application.