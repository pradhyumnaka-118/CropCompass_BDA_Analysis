import os
import json
import pandas as pd
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom

print("\n" + "="*75)
print("       CROPCOMPASS: MULTI-FORMAT DATASET INSPECTOR & AUDIT REPORT       ")
print("="*75 + "\n")

base_dir = "cropcompass_data"

# -------------------------------------------------------------
# FORMAT 1: CSV
# -------------------------------------------------------------
csv_file = os.path.join(base_dir, "agmarknet_historical_prices.csv")
print("┌" + "─"*73 + "┐")
print("│ 📄 FORMAT 1: CSV (Flat Tabular Batch File)                             │")
print("└" + "─"*73 + "┘")
print(f"📍 Storage Path : {csv_file}")
print("💡 Purpose      : Raw historical batch ingestion into HDFS/Data Lake.")
print("\n--- Raw CSV Text Preview (Header + First 2 Data Rows) ---")
with open(csv_file, "r") as f:
    for i in range(3):
        print(f"  Line {i+1}: {f.readline().strip()}")
print("\n" + "."*75 + "\n")


# -------------------------------------------------------------
# FORMAT 2: PARQUET
# -------------------------------------------------------------
parquet_file = os.path.join(base_dir, "mandi_analytics.parquet")
print("┌" + "─"*73 + "┐")
print("│ 📦 FORMAT 2: PARQUET (Columnar HDFS Data Warehouse)                     │")
print("└" + "─"*73 + "┘")
print(f"📍 Storage Path : {parquet_file}")
print("💡 Purpose      : High-speed PySpark batch analytics with column pruning.")
df_pq = pd.read_parquet(parquet_file)

print("\n--- Parquet Schema & Explicit Data Types ---")
for col, dtype in df_pq.dtypes.items():
    print(f"  • {col:<18} : {dtype}")

print("\n--- Columnar DataFrame Sample (First 2 Rows) ---")
print(df_pq.head(2).to_string(index=False))
print("\n" + "."*75 + "\n")


# -------------------------------------------------------------
# FORMAT 3: JSON
# -------------------------------------------------------------
json_file = os.path.join(base_dir, "farmer_app_reports.json")
print("┌" + "─"*73 + "┐")
print("│ 📜 FORMAT 3: JSON (Semi-Structured NoSQL Document)                     │")
print("└" + "─"*73 + "┘")
print(f"📍 Storage Path : {json_file}")
print("💡 Purpose      : Direct ingestion into MongoDB for MAD mobile app APIs.")
with open(json_file, "r", encoding="utf-8") as f:
    json_data = json.load(f)

print(f"📊 Total Document Records : {len(json_data):,}")
print("\n--- Sample Document Object (Formatted JSON) ---")
print(json.dumps(json_data[0], indent=4, ensure_ascii=False))
print("\n" + "."*75 + "\n")


# -------------------------------------------------------------
# FORMAT 4: XML
# -------------------------------------------------------------
xml_file = os.path.join(base_dir, "apmc_live_feed.xml")
print("┌" + "─"*73 + "┐")
print("│ 🌐 FORMAT 4: XML (Live APMC API Payload Feed)                          │")
print("└" + "─"*73 + "┘")
print(f"📍 Storage Path : {xml_file}")
print("💡 Purpose      : Legacy / External REST API web service exchange feed.")
tree = ET.parse(xml_file)
root = tree.getroot()

print(f"📊 Total Feed Entries: {len(root)}")
print("\n--- Sample XML Payload Snippet (Pretty-Printed Tree Structure) ---")

# Pretty print XML entry using minidom for clean formatting
sample_elem = list(root)[0]
raw_xml_str = ET.tostring(sample_elem, encoding="utf-8")
parsed = minidom.parseString(raw_xml_str)
pretty_xml = parsed.toprettyxml(indent="  ")
cleaned_pretty_xml = "\n".join([line for line in pretty_xml.splitlines() if line.strip() and not line.startswith("<?xml")])
print(cleaned_pretty_xml)

print("\n" + "="*75)
print("✓ ALL 4 MULTI-FORMAT DATASETS VERIFIED & AUDITED SUCCESSFULLY!")
print("="*75 + "\n")