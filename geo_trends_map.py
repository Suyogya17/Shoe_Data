import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

# === Settings ===
INPUT = "footwear_cleaned.csv"          # or "footwear_with_clusters.csv"
OUT_DIR = Path(".")
OUT_DIR.mkdir(exist_ok=True)

# === Load & clean ===
df = pd.read_csv(INPUT)

# Normalize column types
for col in ["total_sales_amount", "price_num", "discount"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Basic country cleanup
if "country" not in df.columns:
    raise ValueError("No 'country' column found. Please ensure your CSV has a 'country' column.")

df["country"] = df["country"].astype(str).str.strip()
geo = df.dropna(subset=["country"]).copy()

# Aggregate metrics by country
agg = geo.groupby("country", as_index=False).agg(
    total_sales=("total_sales_amount", "sum"),
    avg_price=("price_num", "mean"),
    avg_discount=("discount", "mean"),
    count=("country", "size"),
)

# Replace NaN with 0 where appropriate
agg["total_sales"] = agg["total_sales"].fillna(0)
agg["avg_price"] = agg["avg_price"].round(2)
agg["avg_discount"] = agg["avg_discount"].round(2)

# Helper to save both HTML and PNG
def save_both(fig, stem):
    html_path = OUT_DIR / f"{stem}.html"
    png_path = OUT_DIR / f"{stem}.png"
    fig.write_html(str(html_path))
    try:
        fig.write_image(str(png_path), scale=2)
        print(f"Saved: {png_path}")
    except Exception as e:
        print(f"(PNG export needs 'kaleido') Saved HTML only: {html_path}  | Error: {e}")
    print(f"Saved: {html_path}")

# 1) Choropleth: Total Sales by Country
fig_sales = px.choropleth(
    agg,
    locations="country",
    locationmode="country names",   # uses country names directly
    color="total_sales",
    title="Total Sales Amount by Country",
    color_continuous_scale="Viridis",
)
fig_sales.update_layout(margin=dict(l=0, r=0, t=50, b=0))
save_both(fig_sales, "geo_total_sales")

# 2) Choropleth: Average Price by Country
fig_price = px.choropleth(
    agg,
    locations="country",
    locationmode="country names",
    color="avg_price",
    title="Average Price by Country",
    color_continuous_scale="Plasma",
)
fig_price.update_layout(margin=dict(l=0, r=0, t=50, b=0))
save_both(fig_price, "geo_avg_price")

# 3) Choropleth: Average Discount by Country
fig_discount = px.choropleth(
    agg,
    locations="country",
    locationmode="country names",
    color="avg_discount",
    title="Average Discount (%) by Country",
    color_continuous_scale="Magma",
)
fig_discount.update_layout(margin=dict(l=0, r=0, t=50, b=0))
save_both(fig_discount, "geo_avg_discount")

# 4) (Optional) Top 10 countries by total sales — quick bar for the thesis
top10 = agg.sort_values("total_sales", ascending=False).head(10)
fig_top10 = px.bar(
    top10,
    x="total_sales",
    y="country",
    orientation="h",
    title="Top 10 Countries by Total Sales",
)
fig_top10.update_layout(margin=dict(l=0, r=0, t=50, b=0), yaxis={"categoryorder":"total ascending"})
save_both(fig_top10, "geo_top10_sales")

print("Geographical maps created (HTML + PNG). Drop the PNGs into your thesis and use the HTML for interactive exploration.")
