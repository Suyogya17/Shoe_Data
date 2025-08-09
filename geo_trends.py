# geo_trends.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv("footwear_cleaned.csv")

# Ensure correct data types
df['total_sales_amount'] = pd.to_numeric(df['total_sales_amount'], errors='coerce')
df['price_num'] = pd.to_numeric(df['price_num'], errors='coerce')
df['discount'] = pd.to_numeric(df['discount'], errors='coerce')

# 1. Sales distribution by country
sales_by_country = df.groupby('country')['total_sales_amount'].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=sales_by_country.values, y=sales_by_country.index, palette="viridis")
plt.title("Total Sales Amount by Country")
plt.xlabel("Total Sales Amount")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("geo_sales_distribution.png", dpi=300)
plt.close()

# 2. Average price by country
avg_price_country = df.groupby('country')['price_num'].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=avg_price_country.values, y=avg_price_country.index, palette="coolwarm")
plt.title("Average Price by Country")
plt.xlabel("Average Price")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("geo_avg_price.png", dpi=300)
plt.close()

# 3. Average discount by country
avg_discount_country = df.groupby('country')['discount'].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x=avg_discount_country.values, y=avg_discount_country.index, palette="magma")
plt.title("Average Discount by Country")
plt.xlabel("Average Discount (%)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("geo_avg_discount.png", dpi=300)
plt.close()

print("Geographical trends analysis complete! Charts saved as PNG.")
