import pandas as pd
import numpy as np

print("=========================================================")
print("     STEP 1: CROPCOMPASS DATA PREPROCESSING & CLEANING   ")
print("=========================================================\n")

raw_file = "agmarknet_mandi_data.csv"
print(f"Loading raw dataset from '{raw_file}'...")
df = pd.read_csv(raw_file)
print(f"Raw Records Count: {len(df):,}")

# 1. Standardize column headers
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

# 2. Drop exact duplicate rows early
before_dedup = len(df)
df = df.drop_duplicates().copy()
print(f"Removed {before_dedup - len(df):,} exact duplicate rows.")

# 3. Convert price columns to numeric
price_cols = ["min_price", "max_price", "modal_price"]
for col in price_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Drop rows missing core analytical fields
required_cols = [c for c in ["modal_price", "commodity", "market_name", "price_date"] if c in df.columns]
df = df.dropna(subset=required_cols).copy()

# 5. Parse and validate price_date strictly
if "price_date" in df.columns:
    parsed_dates = pd.to_datetime(df["price_date"], errors="coerce")
    df = df[parsed_dates.notna()].copy()
    df["price_date"] = parsed_dates.loc[df.index].dt.strftime("%Y-%m-%d")

# 6. Clean text fields
for col in ["state", "district_name", "commodity", "market_name"]:
    if col in df.columns:
        df[col] = (
            df[col]
            .astype(str)
            .str.strip()
            .replace({"": np.nan, "nan": np.nan, "NaN": np.nan, "None": np.nan, "none": np.nan})
        )
        df.loc[df[col].notna(), col] = df.loc[df[col].notna(), col].str.title()

# 7. Recover missing State & District using known Market/District mappings
if "state" in df.columns and "market_name" in df.columns:
    market_to_state = df.dropna(subset=["market_name", "state"]).groupby("market_name")["state"].first().to_dict()
    df["state"] = df["state"].fillna(df["market_name"].map(market_to_state))

if "state" in df.columns and "district_name" in df.columns:
    district_to_state = df.dropna(subset=["district_name", "state"]).groupby("district_name")["state"].first().to_dict()
    df["state"] = df["state"].fillna(df["district_name"].map(district_to_state))

if "district_name" in df.columns and "market_name" in df.columns:
    market_to_dist = df.dropna(subset=["market_name", "district_name"]).groupby("market_name")["district_name"].first().to_dict()
    df["district_name"] = df["district_name"].fillna(df["market_name"].map(market_to_dist))

# 8. Drop any remaining rows where State or District could NOT be verified
before_geo_drop = len(df)
df = df.dropna(subset=["state", "district_name"]).copy()
print(f"Recovered geography via lookup; dropped {before_geo_drop - len(df):,} unverifiable rows.")

# 9. Price sanity & Commodity-Specific IQR Outlier Filtering
df = df[df["modal_price"] > 0].copy()

if "min_price" in df.columns:
    valid_min = df["min_price"].isna() | ((df["min_price"] > 0) & (df["min_price"] <= df["modal_price"]))
    df = df[valid_min].copy()
    df["min_price"] = df["min_price"].fillna(df["modal_price"])

if "max_price" in df.columns:
    valid_max = df["max_price"].isna() | ((df["max_price"] > 0) & (df["max_price"] >= df["modal_price"]))
    df = df[valid_max].copy()
    df["max_price"] = df["max_price"].fillna(df["modal_price"])

# Apply Tukey's Extreme Fence (3 * IQR) per commodity
before_outliers = len(df)
q1 = df.groupby("commodity")["modal_price"].transform(lambda s: s.quantile(0.25))
q3 = df.groupby("commodity")["modal_price"].transform(lambda s: s.quantile(0.75))
iqr = q3 - q1

lower_bound = np.maximum(50, q1 - 3.0 * iqr)
upper_bound = q3 + 3.0 * iqr

df = df[(df["modal_price"] >= lower_bound) & (df["modal_price"] <= upper_bound)].copy()
if "max_price" in df.columns:
    df = df[df["max_price"] <= upper_bound.loc[df.index] * 1.25].copy()

print(f"Removed {before_outliers - len(df):,} statistical price outliers via per-commodity IQR.")

# 10. Clean optional metadata columns (FAQ = Fair Average Quality in Agmarknet)
if "variety" in df.columns:
    df["variety"] = df["variety"].fillna("Other").astype(str).str.strip().replace({"": "Other", "nan": "Other"})
if "grade" in df.columns:
    df["grade"] = df["grade"].fillna("FAQ").astype(str).str.strip().replace({"": "FAQ", "nan": "FAQ"})

cleaned_file = "cleaned_mandi_data.csv"
df.to_csv(cleaned_file, index=False)

print("\n[✓] Cleaning Completed Successfully!")
print("[✓] Zero 'Unknown' states, zero NULL dates, and per-commodity IQR outlier removal.")
print(f"[✓] Cleaned Records Outputted: {len(df):,} rows saved to '{cleaned_file}'")