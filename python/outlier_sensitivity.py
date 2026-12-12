import pandas as pd

# Load the three cleaned datasets
amsterdam = pd.read_csv("data/listings_cleaned.csv")
paris = pd.read_csv("data/paris_listings_cleaned.csv")
bangkok = pd.read_csv("data/bangkok_listings_cleaned.csv")

cities = {
    "Amsterdam": amsterdam,
    "Paris": paris,
    "Bangkok": bangkok
}

for city, df in cities.items():

    prices = pd.to_numeric(df["price_local"], errors="coerce")
    prices = prices[prices > 0].dropna()

    percentile_99 = prices.quantile(0.99)
    capped_prices = prices[prices <= percentile_99]

    print(f"\n--- {city} ---")
    print(f"99th percentile: {percentile_99:.2f}")

    print(f"Original listings: {len(prices)}")
    print(f"Listings after 99th percentile cap: {len(capped_prices)}")

    print(f"Original median: {prices.median():.2f}")
    print(f"Median after cap: {capped_prices.median():.2f}")

    print(f"Original mean: {prices.mean():.2f}")
    print(f"Mean after cap: {capped_prices.mean():.2f}")