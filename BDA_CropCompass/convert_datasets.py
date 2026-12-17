import pandas as pd
import json
import xml.etree.ElementTree as ET
import os

print("=========================================================")
print("     STEP 2: MULTI-FORMAT DATASET GENERATION             ")
print("=========================================================\n")

os.makedirs("cropcompass_data", exist_ok=True)
cleaned_file = "cleaned_mandi_data.csv"

print(f"Loading cleaned data from '{cleaned_file}'...")
df = pd.read_csv(cleaned_file)

# -------------------------------------------------------------
# 1. Format 1: Cleaned Historical CSV (Batch Storage)
# -------------------------------------------------------------
csv_out = "cropcompass_data/agmarknet_historical_prices.csv"
df.to_csv(csv_out, index=False)
print(f"[✓] Format 1 (CSV) generated: {csv_out}")

# -------------------------------------------------------------
# 2. Format 2: Parquet (HDFS / Apache Spark Columnar Warehouse)
# -------------------------------------------------------------
parquet_out = "cropcompass_data/mandi_analytics.parquet"
df.to_parquet(parquet_out, index=False)
print(f"[✓] Format 2 (Parquet) generated: {parquet_out}")

# -------------------------------------------------------------
# 3. Format 3: JSON (MongoDB NoSQL Operational Store)
# -------------------------------------------------------------
karnataka_df = df[df['state'].str.lower() == 'karnataka']
if len(karnataka_df) < 1000:
    karnataka_df = df.head(10000)

json_records = karnataka_df.head(10000).to_dict(orient="records")
json_out = "cropcompass_data/farmer_app_reports.json"

with open(json_out, "w", encoding="utf-8") as f:
    json.dump(json_records, f, indent=2, ensure_ascii=False)
print(f"[✓] Format 3 (JSON - Document store) generated: {json_out} ({len(json_records):,} clean docs)")

# -------------------------------------------------------------
# 4. Format 4: XML (Live APMC API Payload Simulation)
# -------------------------------------------------------------
root = ET.Element("apmc_market_feed")
for idx, row in karnataka_df.head(1000).iterrows():
    mandi_elem = ET.SubElement(root, "mandi_entry", record_id=str(idx))
    for col in df.columns[:8]:
        child = ET.SubElement(mandi_elem, col)
        child.text = str(row[col])

xml_out = "cropcompass_data/apmc_live_feed.xml"
tree = ET.ElementTree(root)
tree.write(xml_out, encoding="utf-8", xml_declaration=True)
print(f"[✓] Format 4 (XML - REST API feed) generated: {xml_out}")

print("\n--- ALL 4 CLEAN MULTI-FORMAT DATASETS READY ---")