import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# === Load cleaned data ===
df = pd.read_csv("footwear_cleaned.csv")

# === Basic summaries ===
summary_counts = df['gender'].value_counts()
summary_avg_price = df.groupby('gender')['price_num'].mean().round(2)
summary_avg_discount = df.groupby('gender')['discount'].mean().round(2)

print("Product counts by gender:\n", summary_counts, "\n")
print("Average price by gender:\n", summary_avg_price, "\n")
print("Average discount by gender:\n", summary_avg_discount, "\n")

# === Price bands ===
bins = [0, 500, 1000, float('inf')]
labels = ['Low (<500)', 'Mid (500–1000)', 'High (>1000)']
df['price_band'] = pd.cut(df['price_num'], bins=bins, labels=labels, include_lowest=True)

# === Charts ===
plt.figure(figsize=(6, 4))
sns.countplot(x='gender', data=df)
plt.title("Product Count by Gender")
plt.savefig("chart_gender_distribution.png", dpi=200)
plt.close()

plt.figure(figsize=(6, 4))
sns.barplot(x=summary_avg_price.index, y=summary_avg_price.values)
plt.title("Average Price by Gender")
plt.ylabel("Average Price")
plt.savefig("chart_avg_price_by_gender.png", dpi=200)
plt.close()

plt.figure(figsize=(7, 5))
sns.countplot(x='price_band', hue='gender', data=df)
plt.title("Price Band Distribution by Gender")
plt.savefig("chart_price_bands_by_gender.png", dpi=200)
plt.close()

top_categories = df['category'].value_counts().head(5).index
df_top = df[df['category'].isin(top_categories)]
plt.figure(figsize=(8, 5))
sns.countplot(x='category', hue='gender', data=df_top)
plt.title("Top 5 Categories by Gender")
plt.savefig("chart_top5_categories_by_gender.png", dpi=200)
plt.close()

# === K-Means Clustering ===
features = ['price_num', 'discount', 'rating', 'sales_count']
cluster_df = df.dropna(subset=features).copy()

# Scale the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(cluster_df[features])

# Run K-Means
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
cluster_df['cluster'] = kmeans.fit_predict(X_scaled)

# Map cluster meaning (based on average price/discount/rating)
cluster_summary = cluster_df.groupby('cluster')[features].mean().round(2)
print("\nCluster Summary (numeric features only):\n", cluster_summary)

# Show gender distribution per cluster
gender_distribution = cluster_df.groupby('cluster')['gender'].value_counts()
print("\nGender distribution per cluster:\n", gender_distribution)

# Save cluster plot
plt.figure(figsize=(8, 6))
sns.scatterplot(data=cluster_df, x='price_num', y='rating', hue='cluster', palette='tab10')
plt.title("K-Means Clusters by Price & Rating")
plt.savefig("chart_clusters_price_rating.png", dpi=200)
plt.close()

cluster_df.to_csv("footwear_with_clusters.csv", index=False)

print("\nCharts saved: chart_gender_distribution.png, chart_avg_price_by_gender.png, chart_price_bands_by_gender.png, chart_top5_categories_by_gender.png, chart_clusters_price_rating.png")
print("Clustered data saved as footwear_with_clusters.csv")
