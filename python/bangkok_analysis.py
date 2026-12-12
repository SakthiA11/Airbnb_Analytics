# ==========================================
# BANGKOK AIRBNB PRICING ANALYSIS
# ==========================================

# 1. IMPORT LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# 2. LOAD DATASET

df = pd.read_csv("data/raw/bangkok_listings.csv")

print("Original dataset shape:", df.shape)


# 3. INITIAL DATA INSPECTION

print("\nMissing values:")
print(df.isnull().sum())

print("\nRoom types:")
print(df["room_type"].value_counts())

print("\nNeighbourhoods:")
print(df["neighbourhood_cleansed"].nunique(), "unique neighbourhoods")


# 4. PRICE DATA CLEANING

df["price"] = (
    df["price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["price"] = pd.to_numeric(df["price"], errors="coerce")


# 5. PRICE SUMMARY

print("\nValid price statistics:")
print(df["price"].describe())

# ==========================================
# 6. DATA CLEANING
# ==========================================

# Remove columns that are completely empty
df_clean = df.dropna(axis=1, how="all")

# Keep listings with valid prices
df_pricing = df_clean[
    df_clean["price"].notna() &
    (df_clean["price"] > 0)
].copy()

print("\nCleaned dataset shape:", df_clean.shape)
print("Listings with valid prices:", len(df_pricing))

# Check duplicate listing IDs
print("Duplicate listing IDs:", df_clean["id"].duplicated().sum())

# Check missing neighbourhoods
print(
    "Missing neighbourhoods:",
    df_clean["neighbourhood_cleansed"].isna().sum()
)


# ==========================================
# 7. PREPARE CLEANED DATA
# ==========================================

# Use the cleaned pricing dataset
df_clean = df_pricing.copy()

# Rename price column
df_clean = df_clean.rename(columns={"price": "price_local"})

# Add currency
df_clean["currency"] = "THB"

# Export cleaned dataset
df_clean.to_csv("bangkok_listings_cleaned.csv", index=False)

print("\nCleaned Bangkok dataset exported successfully!")
print("Final dataset shape:", df_clean.shape)


# ==========================================
# 8. PREPARE MYSQL EXPORT
# ==========================================

mysql_columns = [
    "id",
    "host_id",
    "neighbourhood_cleansed",
    "latitude",
    "longitude",
    "property_type",
    "room_type",
    "accommodates",
    "bedrooms",
    "beds",
    "price_local",
    "currency",
    "minimum_nights",
    "maximum_nights",
    "availability_365",
    "number_of_reviews",
    "review_scores_rating",
    "estimated_revenue_l365d"
]

df_mysql = df_clean[mysql_columns].copy()

# Rename neighbourhood column
df_mysql = df_mysql.rename(
    columns={"neighbourhood_cleansed": "neighbourhood"}
)

# Export MySQL-ready dataset
df_mysql.to_csv("bangkok_mysql.csv", index=False)

print("\nBangkok MySQL file exported successfully!")
print("MySQL dataset shape:", df_mysql.shape)


# ==========================================
# 9. VISUALISATIONS
# ==========================================

# Chart 1: Listing Count by Room Type

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df_clean,
    x="room_type",
    order=df_clean["room_type"].value_counts().index
)

plt.title("Bangkok - Listing Count by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Number of Listings")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("chart_01_bangkok_room_type_count.png")
plt.show()


# Chart 2: Price Distribution

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df_pricing,
    x="price",
    bins=50
)

plt.title("Bangkok - Price Distribution")
plt.xlabel("Price (THB)")
plt.ylabel("Number of Listings")
plt.tight_layout()

plt.savefig("chart_02_bangkok_price_distribution.png")
plt.show()

# Chart 3: Median Price by Room Type

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df_pricing,
    x="room_type",
    y="price",
    estimator="median",
    errorbar=None
)

plt.title("Bangkok - Median Price by Room Type")
plt.xlabel("Room Type")
plt.ylabel("Median Price (THB)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("chart_03_bangkok_median_price_room_type.png")
plt.show()

# Chart 4: Median Price by Accommodation Capacity

df_pricing["capacity_group"] = pd.cut(
    df_pricing["accommodates"],
    bins=[0, 2, 4, 6, float("inf")],
    labels=["1-2 guests", "3-4 guests", "5-6 guests", "7+ guests"]
)

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df_pricing,
    x="capacity_group",
    y="price",
    estimator="median",
    errorbar=None
)

plt.title("Bangkok - Median Price by Accommodation Capacity")
plt.xlabel("Accommodation Capacity")
plt.ylabel("Median Price (THB)")
plt.tight_layout()

plt.savefig("chart_04_bangkok_median_price_capacity.png")
plt.show()

# Chart 5: Top 10 Neighbourhoods by Median Price

neighbourhood_prices = (
    df_pricing.groupby("neighbourhood_cleansed")["price"]
    .median()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=neighbourhood_prices,
    x="price",
    y="neighbourhood_cleansed",
    errorbar=None
)

plt.title("Bangkok - Top 10 Neighbourhoods by Median Price")
plt.xlabel("Median Price (THB)")
plt.ylabel("Neighbourhood")
plt.tight_layout()

plt.savefig("chart_05_bangkok_neighbourhood_prices.png")
plt.show()

# Chart 6: Price vs Accommodation Capacity

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df_pricing,
    x="accommodates",
    y="price",
    alpha=0.4
)

plt.title("Bangkok - Price vs Accommodation Capacity")
plt.xlabel("Number of Guests")
plt.ylabel("Price (THB)")
plt.tight_layout()

plt.savefig("chart_06_bangkok_price_vs_capacity.png")
plt.show()

# Chart 7: Price vs Availability

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df_pricing,
    x="availability_365",
    y="price",
    alpha=0.4
)

plt.title("Bangkok - Price vs Availability")
plt.xlabel("Availability (Days)")
plt.ylabel("Price (THB)")
plt.tight_layout()

plt.savefig("chart_07_bangkok_price_vs_availability.png")
plt.show()

# ==========================================
# 10. EXPORT DASHBOARD DATA
# ==========================================

df_dashboard = df_clean[
    [
        "id",
        "neighbourhood_cleansed",
        "room_type",
        "accommodates",
        "price_local",
        "currency",
        "availability_365",
        "number_of_reviews",
        "review_scores_rating"
    ]
].copy()

# Rename neighbourhood column
df_dashboard = df_dashboard.rename(
    columns={"neighbourhood_cleansed": "neighbourhood"}
)

# Add city name
df_dashboard["city"] = "Bangkok"

# Export dashboard data
df_dashboard.to_csv("bangkok_dashboard.csv", index=False)

print("\nBangkok dashboard data exported successfully!")
print("Dashboard dataset shape:", df_dashboard.shape)

# ==========================================
# 11. SUMMARY TABLES
# ==========================================

# Summary 1: Median Price by Room Type

room_type_summary = (
    df_pricing.groupby("room_type")
    .agg(
        median_price=("price", "median"),
        listing_count=("price", "count")
    )
    .reset_index()
)

room_type_summary["city"] = "Bangkok"

room_type_summary = room_type_summary[
    ["city", "room_type", "median_price", "listing_count"]
]

print("\n--- MEDIAN PRICE BY ROOM TYPE ---")
print(room_type_summary)

# Summary 2: Median Price by Neighbourhood

neighbourhood_summary = (
    df_pricing.groupby("neighbourhood_cleansed")
    .agg(
        median_price=("price", "median"),
        listing_count=("price", "count")
    )
    .reset_index()
    .sort_values("median_price", ascending=False)
)

neighbourhood_summary["city"] = "Bangkok"

neighbourhood_summary = neighbourhood_summary[
    ["city", "neighbourhood_cleansed", "median_price", "listing_count"]
]

print("\n--- MEDIAN PRICE BY NEIGHBOURHOOD ---")
print(neighbourhood_summary)

# Summary 3: Median Price by Accommodation Capacity

capacity_summary = (
    df_pricing.groupby("capacity_group", observed=False)
    .agg(
        median_price=("price", "median"),
        listing_count=("price", "count")
    )
    .reset_index()
)

capacity_summary["city"] = "Bangkok"

capacity_summary = capacity_summary[
    ["city", "capacity_group", "median_price", "listing_count"]
]

print("\n--- MEDIAN PRICE BY CAPACITY ---")
print(capacity_summary)

# ==========================================
# 12. EXPORT SUMMARY TABLES
# ==========================================

with pd.ExcelWriter("bangkok_summary_tables.xlsx") as writer:

    room_type_summary.to_excel(
        writer, sheet_name="Room_Type_Summary", index=False
    )

    neighbourhood_summary.to_excel(
        writer, sheet_name="Neighbourhood_Summary", index=False
    )

    capacity_summary.to_excel(
        writer, sheet_name="Capacity_Summary", index=False
    )

print("\nBangkok summary tables exported successfully!")