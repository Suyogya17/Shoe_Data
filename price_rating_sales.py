import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("footwear_with_clusters.csv")

# Ensure numeric types
df['price_num'] = pd.to_numeric(df['price_num'], errors='coerce')
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
df['sales_count'] = pd.to_numeric(df['sales_count'], errors='coerce')

# Drop rows with missing key values
df = df.dropna(subset=['price_num', 'rating', 'sales_count'])

# Select top N products by sales for labeling
TOP_N = 5
top_sellers = df.nlargest(TOP_N, 'sales_count')

# Scatter plot: Price vs Rating, bubble size = Sales, color = Gender
plt.figure(figsize=(10, 7))
sns.scatterplot(
    data=df,
    x='price_num',
    y='rating',
    size='sales_count',
    hue='gender',
    sizes=(50, 500),
    alpha=0.7,
    palette='Set2'
)

# Label top sellers
for _, row in top_sellers.iterrows():
    label = f"{row['category']} ({int(row['sales_count'])})" if 'category' in df.columns else f"Sales: {int(row['sales_count'])}"
    plt.text(row['price_num'] + 10, row['rating'] + 0.02, label, fontsize=9, color='black')

plt.title("Price vs Rating (Bubble Size = Sales Count) - Gender")
plt.xlabel("Price")
plt.ylabel("Rating")
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig("chart_price_rating_sales_gender_labeled.png", dpi=200)
plt.close()

# Scatter plot: Price vs Rating, bubble size = Sales, color = Cluster
if 'cluster' in df.columns:
    plt.figure(figsize=(10, 7))
    sns.scatterplot(
        data=df,
        x='price_num',
        y='rating',
        size='sales_count',
        hue='cluster',
        sizes=(50, 500),
        alpha=0.7,
        palette='tab10'
    )

    # Label top sellers
    for _, row in top_sellers.iterrows():
        label = f"{row['category']} ({int(row['sales_count'])})" if 'category' in df.columns else f"Sales: {int(row['sales_count'])}"
        plt.text(row['price_num'] + 10, row['rating'] + 0.02, label, fontsize=9, color='black')

    plt.title("Price vs Rating (Bubble Size = Sales Count) - Cluster")
    plt.xlabel("Price")
    plt.ylabel("Rating")
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig("chart_price_rating_sales_cluster_labeled.png", dpi=200)
    plt.close()

print(f"Labeled charts saved as:\n - chart_price_rating_sales_gender_labeled.png\n - chart_price_rating_sales_cluster_labeled.png")
