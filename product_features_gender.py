import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load cleaned data
df = pd.read_csv("footwear_cleaned.csv")

# Create output folder
Path("feature_charts_gender").mkdir(exist_ok=True)

# Ensure proper datatypes
for col in ["price_num", "discount", "rating"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Filter out missing gender
df = df.dropna(subset=["gender"])
df["gender"] = df["gender"].str.lower().str.strip()

# ===== 1. Category distribution by gender =====
if "category" in df.columns:
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, y="category", hue="gender",
                  order=df["category"].value_counts().index, palette="Set2")
    plt.title("Product Count by Category & Gender")
    plt.xlabel("Count")
    plt.ylabel("Category")
    plt.legend(title="Gender")
    plt.tight_layout()
    plt.savefig("feature_charts_gender/category_gender.png", dpi=300)
    plt.close()

# ===== 2. Top brands by gender =====
if "brand" in df.columns:
    top_brands = df["brand"].value_counts().head(10).index
    brand_df = df[df["brand"].isin(top_brands)]
    plt.figure(figsize=(10, 6))
    sns.countplot(data=brand_df, x="brand", hue="gender", palette="coolwarm")
    plt.title("Top 10 Brands by Gender")
    plt.xticks(rotation=45)
    plt.ylabel("Count")
    plt.xlabel("Brand")
    plt.legend(title="Gender")
    plt.tight_layout()
    plt.savefig("feature_charts_gender/top_brands_gender.png", dpi=300)
    plt.close()

# ===== 3. Average price per category by gender =====
if "category" in df.columns:
    avg_price_cat = df.groupby(["category", "gender"])["price_num"].mean().reset_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(data=avg_price_cat, x="price_num", y="category", hue="gender", palette="Set1")
    plt.title("Average Price by Category & Gender")
    plt.xlabel("Average Price")
    plt.ylabel("Category")
    plt.legend(title="Gender")
    plt.tight_layout()
    plt.savefig("feature_charts_gender/avg_price_category_gender.png", dpi=300)
    plt.close()

# ===== 4. Average rating per category by gender =====
if "category" in df.columns and "rating" in df.columns:
    avg_rating_cat = df.groupby(["category", "gender"])["rating"].mean().reset_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(data=avg_rating_cat, x="rating", y="category", hue="gender", palette="muted")
    plt.title("Average Rating by Category & Gender")
    plt.xlabel("Average Rating")
    plt.ylabel("Category")
    plt.legend(title="Gender")
    plt.tight_layout()
    plt.savefig("feature_charts_gender/avg_rating_category_gender.png", dpi=300)
    plt.close()

# ===== 5. Average discount per category by gender =====
if "category" in df.columns:
    avg_discount_cat = df.groupby(["category", "gender"])["discount"].mean().reset_index()
    plt.figure(figsize=(10, 6))
    sns.barplot(data=avg_discount_cat, x="discount", y="category", hue="gender", palette="Spectral")
    plt.title("Average Discount (%) by Category & Gender")
    plt.xlabel("Average Discount (%)")
    plt.ylabel("Category")
    plt.legend(title="Gender")
    plt.tight_layout()
    plt.savefig("feature_charts_gender/avg_discount_category_gender.png", dpi=300)
    plt.close()

print("Per-gender product feature charts saved in 'feature_charts_gender' folder.")
