import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("footwear_with_clusters.csv")

# Ensure numeric
df['discount'] = pd.to_numeric(df['discount'], errors='coerce')
df['sales_count'] = pd.to_numeric(df['sales_count'], errors='coerce')
df['price_num'] = pd.to_numeric(df['price_num'], errors='coerce')
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Drop missing values
df = df.dropna(subset=['discount', 'sales_count', 'gender'])

# ===== 1) Overall Discount vs Sales by Gender =====
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=df,
    x='discount',
    y='sales_count',
    hue='gender',
    alpha=0.7
)
plt.title("Impact of Discount on Sales (by Gender)")
plt.xlabel("Discount (%)")
plt.ylabel("Sales Count")
plt.legend(title="Gender")
plt.savefig("chart_discount_vs_sales_gender.png", dpi=200)
plt.close()

# ===== 2) Bubble Chart: Discount vs Sales (by Gender) =====
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=df,
    x='discount',
    y='sales_count',
    size='price_num',
    hue='gender',
    sizes=(50, 500),
    alpha=0.7
)
plt.title("Discount vs Sales (Bubble Size = Price, by Gender)")
plt.xlabel("Discount (%)")
plt.ylabel("Sales Count")
plt.legend(title="Gender", bbox_to_anchor=(1.05, 1), loc='upper left')
plt.savefig("chart_discount_vs_sales_pricebubble_gender.png", dpi=200)
plt.close()

# ===== 3) Discount vs Rating (by Gender) =====
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=df,
    x='discount',
    y='rating',
    hue='gender',
    alpha=0.7
)
plt.title("Discount vs Rating (by Gender)")
plt.xlabel("Discount (%)")
plt.ylabel("Rating")
plt.legend(title="Gender")
plt.savefig("chart_discount_vs_rating_gender.png", dpi=200)
plt.close()

# ===== 4) Correlation by Gender =====
print("Correlation between Discount and Sales by Gender:")
for g in df['gender'].unique():
    subset = df[df['gender'] == g]
    corr_val = subset['discount'].corr(subset['sales_count'])
    print(f"  {g.capitalize()}: {corr_val:.2f}")
