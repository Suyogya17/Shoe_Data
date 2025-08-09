import pandas as pd
import numpy as np
import re
from pathlib import Path

# Load CSV
src_path = Path("amazondata00.csv")
df = pd.read_csv(src_path, encoding="utf-8")

# Standardize column names
def to_snake(name: str) -> str:
    s = re.sub(r'[^A-Za-z0-9]+', '_', str(name).strip().lower())
    s = re.sub(r'_+', '_', s).strip('_')
    return s or "col"

df.columns = [to_snake(c) for c in df.columns]

# Remove empty rows
df.dropna(how="all", inplace=True)

# Normalize gender
gender_cols = [c for c in df.columns if re.search(r'gender|sex', c)]
if gender_cols:
    gcol = gender_cols[0]
    def norm_gender(x):
        if pd.isna(x): return np.nan
        s = str(x).strip().lower()
        if s in {"m", "male", "men", "man", "boys", "boy"}: return "male"
        if s in {"f", "female", "women", "woman", "girls", "girl"}: return "female"
        if "uni" in s: return "unisex"
        if "men" in s: return "male"
        if "women" in s or "ladies" in s: return "female"
        return np.nan
    df[gcol] = df[gcol].apply(norm_gender)

# Convert price columns to numeric
price_candidates = [c for c in df.columns if re.search(r'price|amount|mrp|list_price|selling_price', c)]
if price_candidates:
    pcol = price_candidates[0]
    df[pcol + "_num"] = pd.to_numeric(df[pcol], errors="coerce")

# Remove duplicates
df.drop_duplicates(inplace=True)

# Strip whitespace from text fields
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Save cleaned file
df.to_csv("footwear_cleaned.csv", index=False)

# Show preview
print(df.head(50))
print(f"Cleaned rows: {len(df)}")
