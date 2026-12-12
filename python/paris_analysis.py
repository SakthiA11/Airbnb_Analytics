# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv("data/raw/paris_listings.csv")

# ==========================================
# 3. INITIAL DATA INSPECTION
# ==========================================

print(df.head())
print("Dataset shape:", df.shape)
print("Total columns:", len(df.columns))
print(df.columns.tolist())
print(df.isnull().sum().sort_values(ascending=False).head(20))
important_columns = [
    "price",
    "room_type",
    "accommodates",
    "availability_365",
    "number_of_reviews",
    "review_scores_rating",
    "host_id"
]

print(df[important_columns].isnull().sum())
print(df["price"].head(15))
print(df["price"].dtype)
print(df["price"].head(10))

df["price"] = pd.to_numeric(
    df["price"].str.replace("$", "", regex=False).str.replace(",", ""),
    errors="coerce"
)


print(df["price"].head(15))
print("Price data type:", df["price"].dtype)
print(df["price"].describe())
print(df.nlargest(10, "price")[["name", "room_type", "price"]])
print(df["price"].quantile([0.90, 0.95, 0.99]))
print(df["room_type"].value_counts())
print(df.groupby("room_type")["price"].median().sort_values(ascending=False))
print("Duplicate listing IDs:", df["id"].duplicated().sum())
print("Missing prices:", df["price"].isnull().sum())
print("Available prices:", df["price"].notnull().sum())
print(df[["room_type", "accommodates", "availability_365", "number_of_reviews"]].isnull().sum())
print(df[["room_type", "accommodates", "availability_365", "number_of_reviews", "price"]].dtypes)
print(df["neighbourhood_cleansed"].value_counts().head(10))
print(
    df.groupby("neighbourhood_cleansed")["price"]
    .median()
    .sort_values(ascending=False)
    .head(10)
)
print(df["host_id"].value_counts().head(10))
print("Unique hosts:", df["host_id"].nunique())
print(df["availability_365"].mean())
print(df["availability_365"].describe())
print(df["number_of_reviews"].mean())
print(df["review_scores_rating"].describe())
print(df.groupby("room_type")["review_scores_rating"].mean().sort_values(ascending=False))
print("Hosts with multiple listings:", (df["host_id"].value_counts() > 1).sum())
host_counts = df["host_id"].value_counts()
multi_host_ids = host_counts[host_counts > 1].index

print("Listings managed by multi-listing hosts:", df["host_id"].isin(multi_host_ids).sum())
print(df[["price", "availability_365"]].corr())

# ==========================================
# 4. DATA CLEANING
# ==========================================

df_clean = df.copy()

print("Working dataset:", df_clean.shape)
print(df_clean.isnull().sum().sort_values(ascending=False).head(15))
df_clean = df_clean.dropna(axis=1, how="all")

print("Updated dataset:", df_clean.shape)

# ==========================================
# 5. PREPARE DATA FOR MYSQL
# ==========================================

print(df_clean[[
    "price",
    "review_scores_rating",
    "host_id",
    "room_type",
    "availability_365",
    "number_of_reviews"
]].isnull().sum())
df_pricing = df_clean.dropna(subset=["price"])

print("Pricing dataset:", df_pricing.shape)
print("Zero or negative prices:", (df_pricing["price"] <= 0).sum())
print("Duplicate IDs:", df_clean["id"].duplicated().sum())
df_clean.to_csv("paris_listings_cleaned.csv", index=False)

print("Cleaned dataset exported successfully!")

df_check = pd.read_csv("paris_listings_cleaned.csv")

print("Exported dataset:", df_check.shape)
df_clean = df_clean.rename(columns={"price": "price_local"})
df_clean["currency"] = "EUR"

df_clean.to_csv("paris_listings_cleaned.csv", index=False)

print(df_clean[["price_local", "currency"]].head())
print("Dataset shape:", df_clean.shape)
print("Missing prices:", df_clean["price_local"].isnull().sum())
print("Currency:", df_clean["currency"].unique())
print(df_clean.select_dtypes(include=["object"]).columns.tolist())
print(df_clean[[
    "last_scraped",
    "calendar_last_scraped",
    "first_review",
    "last_review"
]].dtypes)
date_columns = [
    "last_scraped",
    "calendar_last_scraped",
    "first_review",
    "last_review"
]

for col in date_columns:
    df_clean[col] = pd.to_datetime(df_clean[col], errors="coerce")

print(df_clean[date_columns].dtypes)
df_clean.to_csv("paris_listings_cleaned.csv", index=False)

print("Final cleaned dataset saved!")
print("Dataset shape:", df_clean.shape)
print(df_clean.columns.tolist())
print(df_clean.dtypes.to_string())
boolean_columns = [
    "host_is_superhost",
    "host_has_profile_pic",
    "host_identity_verified",
    "has_availability"
]

for col in boolean_columns:
    print(f"\n{col}:")
    print(df_clean[col].value_counts(dropna=False))

for col in boolean_columns:
    df_clean[col] = df_clean[col].map({"t": True, "f": False})

print(df_clean[boolean_columns].dtypes)
df_clean["has_availability"] = df_clean["has_availability"].astype("boolean")

print(df_clean[boolean_columns].dtypes)
df_clean.to_csv("paris_listings_cleaned.csv", index=False)

print("Updated dataset saved!")
print("Dataset shape:", df_clean.shape)
print(df_clean.isnull().sum()[df_clean.isnull().sum() > 0].sort_values(ascending=False))

df_mysql = df_clean[[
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
]].copy()

df_mysql = df_mysql.rename(
    columns={"neighbourhood_cleansed": "neighbourhood"}
)

print("MySQL dataset shape:", df_mysql.shape)
print(df_mysql.columns.tolist())
df_mysql.to_csv("Paris_mysql.csv", index=False, na_rep=r"\N")

print("MySQL import file exported successfully!")

# ==========================================
# 6. DATA VISUALISATION
# ==========================================

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df_clean,
    x="room_type",
    order=df_clean["room_type"].value_counts().index
)

plt.title("Airbnb Listings by Room Type - Paris")
plt.xlabel("Room Type")
plt.ylabel("Number of Listings")
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig("paris_chart_01_room_type_distribution.png", dpi=300, bbox_inches="tight")
plt.show()

# Chart 2: Median price by room type

median_prices = (
    df_clean.groupby("room_type")["price_local"]
    .median()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=median_prices,
    x="room_type",
    y="price_local"
)

plt.title("Median Airbnb Price by Room Type - Paris")
plt.xlabel("Room Type")
plt.ylabel("Median Price (EUR)")
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig("paris_chart_02_median_price_by_room_type.png",
            dpi=300, bbox_inches="tight")
plt.show()

# Chart 3: Top 10 neighbourhoods by listing count

top_neighbourhoods = (
    df_clean["neighbourhood_cleansed"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_neighbourhoods.columns = ["neighbourhood", "total_listings"]

plt.figure(figsize=(11, 6))

sns.barplot(
    data=top_neighbourhoods,
    x="total_listings",
    y="neighbourhood"
)

plt.title("Top 10 Paris Neighbourhoods by Airbnb Listings")
plt.xlabel("Number of Listings")
plt.ylabel("Neighbourhood")

plt.tight_layout()
plt.savefig("paris_chart_03_top_neighbourhoods.png",
            dpi=300, bbox_inches="tight")
plt.show()

# Chart 4: Top 10 neighbourhoods by median price

neighbourhood_prices = (
    df_clean.groupby("neighbourhood_cleansed")
    .agg(
        median_price=("price_local", "median"),
        priced_listings=("price_local", "count")
    )
    .query("priced_listings >= 20")
    .sort_values("median_price", ascending=False)
    .head(10)
    .reset_index()
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=neighbourhood_prices,
    x="median_price",
    y="neighbourhood_cleansed"
)

plt.title("Top 10 Neighbourhoods by Median Airbnb Price")
plt.xlabel("Median Price (Local Currency)")
plt.ylabel("Neighbourhood")

plt.tight_layout()
plt.savefig("paris_chart_04_neighbourhood_median_prices.png",
            dpi=300, bbox_inches="tight")
plt.show()

# Chart 5: Availability by room type

plt.figure(figsize=(9, 5))

sns.boxplot(
    data=df_clean,
    x="room_type",
    y="availability_365"
)

plt.title("Availability by Room Type - Paris")
plt.xlabel("Room Type")
plt.ylabel("Available Days (Next 365 Days)")
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig("paris_chart_05_availability_by_room_type.png",
            dpi=300, bbox_inches="tight")
plt.show()

# Chart 6: Average guest rating by room type

rating_data = (
    df_clean.groupby("room_type")["review_scores_rating"]
    .mean()
    .reset_index()
    .sort_values("review_scores_rating", ascending=False)
)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=rating_data,
    x="room_type",
    y="review_scores_rating"
)

plt.title("Average Guest Rating by Room Type - Paris")
plt.xlabel("Room Type")
plt.ylabel("Average Rating")
plt.ylim(0, 5)
plt.xticks(rotation=15)

plt.tight_layout()
plt.savefig("paris_chart_06_guest_ratings.png",
            dpi=300, bbox_inches="tight")
plt.show()

# Chart 7: Price vs accommodation capacity

price_capacity = df_clean.dropna(
    subset=["price_local", "accommodates"]
)

price_capacity = price_capacity[
    (price_capacity["price_local"] > 0) &
    (price_capacity["price_local"] <= price_capacity["price_local"].quantile(0.99))
]

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=price_capacity,
    x="accommodates",
    y="price_local",
    alpha=0.4
)

plt.title("Airbnb Price vs Accommodation Capacity - Paris")
plt.xlabel("Number of Guests Accommodated")
plt.ylabel("Price (Local Currency)")

plt.tight_layout()
plt.savefig("paris_chart_07_price_vs_capacity.png",
            dpi=300, bbox_inches="tight")
plt.show()

# EXPORT DASHBOARD DATA
dashboard_columns = [
    "neighbourhood_cleansed",
    "room_type",
    "price_local",
    "accommodates",
    "availability_365",
    "number_of_reviews",
    "review_scores_rating"
]

dashboard_df = df_clean[dashboard_columns].copy()

dashboard_df.to_csv(
    "Paris_dashboard.csv",
    index=False
)

print("Dashboard dataset exported successfully!") 

# PRICE VALIDATION

print("\n--- PRICE VALIDATION ---")
print("Original price data type:", df_clean["price_local"].dtype)
prices = pd.to_numeric(df_clean["price_local"], errors="coerce")

print("Total listings:", len(prices))
print("Missing prices:", prices.isna().sum())
print("Zero prices:", (prices == 0).sum())
print("Negative prices:", (prices < 0).sum())

valid_prices = prices[prices > 0]

print("\nValid price statistics:")
print("Median:", valid_prices.median())
print("Mean:", valid_prices.mean())
print("95th percentile:", valid_prices.quantile(0.95))
print("99th percentile:", valid_prices.quantile(0.99))
print("Maximum:", valid_prices.max())

print(df["price"].dropna().head(10).tolist())

# SUMMARY TABLE 1: MEDIAN PRICE BY ROOM TYPE

valid_df = df_clean[df_clean["price_local"] > 0].copy()

room_type_summary = (
    valid_df.groupby("room_type")
    .agg(
        median_price=("price_local", "median"),
        listing_count=("id", "count")
    )
    .reset_index()
)

room_type_summary.insert(0, "city", "Paris")

print("\n--- MEDIAN PRICE BY ROOM TYPE ---")
print(room_type_summary)

room_type_summary.to_csv(
    "paris_summary_median_price_room_type.csv",
    index=False
)
room_type_summary.to_csv(
    "paris_summary_median_price_room_type.tsv",
    sep="\t",
    index=False
)

# SUMMARY TABLE 2: MEDIAN PRICE BY NEIGHBOURHOOD

neighbourhood_summary = (
    valid_df.groupby("neighbourhood_cleansed")
    .agg(
        median_price=("price_local", "median"),
        listing_count=("id", "count")
    )
    .reset_index()
)

neighbourhood_summary.insert(0, "city", "Paris")

neighbourhood_summary = neighbourhood_summary.sort_values(
    "median_price",
    ascending=False
)

print("\n--- MEDIAN PRICE BY NEIGHBOURHOOD ---")
print(neighbourhood_summary.head(10))

neighbourhood_summary.to_csv(
    "paris_summary_median_price_neighbourhood.csv",
    index=False
)

# SUMMARY TABLE 3: MEDIAN PRICE BY ACCOMMODATION CAPACITY

valid_capacity_df = valid_df.dropna(subset=["accommodates"]).copy()

valid_capacity_df["capacity_group"] = pd.cut(
    valid_capacity_df["accommodates"],
    bins=[0, 2, 4, 6, float("inf")],
    labels=["1-2 guests", "3-4 guests", "5-6 guests", "7+ guests"]
)

capacity_summary = (
    valid_capacity_df.groupby("capacity_group", observed=True)
    .agg(
        median_price=("price_local", "median"),
        listing_count=("id", "count")
    )
    .reset_index()
)

capacity_summary.insert(0, "city", "Paris")

print("\n--- MEDIAN PRICE BY CAPACITY ---")
print(capacity_summary)

capacity_summary.to_csv(
    "paris_summary_median_price_capacity.csv",
    index=False
)


import pandas as pd

files = {
    "Room_Type_Summary": "paris_summary_median_price_room_type.csv",
    "Neighbourhood_Summary": "paris_summary_median_price_neighbourhood.csv",
    "Capacity_Summary": "paris_summary_median_price_capacity.csv",
}

with pd.ExcelWriter("paris_summary_tables.xlsx", engine="openpyxl") as writer:
    for sheet, csv_file in files.items():
        pd.read_csv(csv_file).to_excel(
            writer,
            sheet_name=sheet,
            index=False
        )

print("Done: paris_summary_tables.xlsx")
