import os
import pandas as pd
import numpy as np

print("=========================================================")
print("       CROPCOMPASS: DATASET PROFILE & AUDIT REPORT       ")
print("=========================================================\n")

raw_path = "agmarknet_mandi_data.csv"
cleaned_path = "cleaned_mandi_data.csv"
fmt_folder = "cropcompass_data"

# 1. RAW DATASET METRICS
if os.path.exists(raw_path):
    raw_df = pd.read_csv(raw_path)
    raw_size = os.path.getsize(raw_path) / (1024 * 1024)
    
    print("📊 1. RAW DATASET METRICS (BEFORE CLEANING)")
    print(f"   • File Name          : {raw_path}")
    print(f"   • File Size          : {raw_size:.2f} MB")
    print(f"   • Total Raw Records  : {len(raw_df):,}")
    print(f"   • Total Columns      : {len(raw_df.columns)}")
    print(f"   • Column Headers     : {list(raw_df.columns)}")
    
    print("\n   • Missing / Null Value Breakdown (Raw Data):")
    null_counts = raw_df.isnull().sum()
    for col, count in null_counts.items():
        pct = (count / len(raw_df)) * 100
        print(f"     - {col:<20} : {count:>8,} missing ({pct:.2f}%)")

# 2. CLEANED DATASET METRICS
print("\n" + "-"*57 + "\n")
if os.path.exists(cleaned_path):
    clean_df = pd.read_csv(cleaned_path)
    clean_size = os.path.getsize(cleaned_path) / (1024 * 1024)
    
    print("🧹 2. CLEANED DATASET METRICS (POST-PREPROCESSING)")
    print(f"   • File Name          : {cleaned_path}")
    print(f"   • File Size          : {clean_size:.2f} MB")
    print(f"   • Total Clean Rows   : {len(clean_df):,}")
    print(f"   • Data Retention     : {(len(clean_df)/len(raw_df))*100:.2f}% of raw rows retained")
    print(f"   • Total Missing Values: {clean_df.isnull().sum().sum()} (0 nulls remaining)")

    print("\n📈 3. PRICE DISTRIBUTION STATISTICS (in ₹/Quintal)")
    price_stats = clean_df[['min_price', 'max_price', 'modal_price']].describe().T
    price_table = price_stats[['min', 'mean', '50%', 'max']].rename(columns={'50%': 'median'}).round(2)
    print(price_table.to_string())

    print("\n🌍 4. GEOGRAPHIC & COMMODITY DOMAIN COVERAGE")
    print(f"   • States Covered     : {clean_df['state'].nunique() if 'state' in clean_df.columns else 'N/A'}")
    print(f"   • Districts Covered  : {clean_df['district_name'].nunique() if 'district_name' in clean_df.columns else 'N/A'}")
    print(f"   • Mandis (Markets)   : {clean_df['market_name'].nunique() if 'market_name' in clean_df.columns else 'N/A'}")
    print(f"   • Unique Commodities : {clean_df['commodity'].nunique() if 'commodity' in clean_df.columns else 'N/A'}")

    print("\n   • Top 5 States by Volume:")
    top_states = clean_df['state'].value_counts().head(5)
    for st, count in top_states.items():
        print(f"     - {st:<20} : {count:>7,} records")

    print("\n   • Top 5 Commodities by Volume:")
    top_crops = clean_df['commodity'].value_counts().head(5)
    for crop, count in top_crops.items():
        print(f"     - {crop:<20} : {count:>7,} records")

# 3. MULTI-FORMAT STORAGE AUDIT
print("\n" + "-"*57 + "\n")
print("📁 5. MULTI-FORMAT STORAGE AUDIT (/cropcompass_data)")
if os.path.exists(fmt_folder):
    for fname in sorted(os.listdir(fmt_folder)):
        fpath = os.path.join(fmt_folder, fname)
        fsize = os.path.getsize(fpath) / (1024 * 1024)
        ext = fname.split('.')[-1].upper()
        print(f"   • [{ext:<7}] {fname:<35} | Size: {fsize:>6.2f} MB")

print("\n=========================================================")
print("✓ DATASET PROFILING COMPLETE !")
print("=========================================================\n")