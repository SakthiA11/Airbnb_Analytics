import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

# 1. Load the three cleaned datasets
files = {
    "Amsterdam": "data/listings_cleaned.csv",
    "Paris": "data/paris_listings_cleaned.csv",
    "Bangkok": "data/bangkok_listings_cleaned.csv"
}

results = []

# 2. Run regression separately for each city
for city, file in files.items():

    print(f"\n========== {city} REGRESSION ==========")

    df = pd.read_csv(file)

    # 3. Keep valid prices and required columns
    df = df[
        (df["price_local"] > 0)
    ][["price_local", "accommodates", "room_type",
       "neighbourhood_cleansed"]].dropna().copy()

    # 4. Set Private room as the room-type baseline
    room_types = sorted(df["room_type"].unique())
    if "Private room" not in room_types:
        print("Private room not found. Skipping this city.")
        continue

    room_types = ["Private room"] + [
        x for x in room_types if x != "Private room"
    ]

    df["room_type"] = pd.Categorical(
        df["room_type"], categories=room_types
    )

    # 5. Set the most common neighbourhood as baseline
    baseline = df["neighbourhood_cleansed"].value_counts().idxmax()

    neighbourhoods = [baseline] + sorted(
        x for x in df["neighbourhood_cleansed"].unique()
        if x != baseline
    )

    df["neighbourhood_cleansed"] = pd.Categorical(
        df["neighbourhood_cleansed"],
        categories=neighbourhoods
    )

    # 6. Create log price and fit regression
    df["log_price"] = np.log(df["price_local"])

    model = smf.ols(
        "log_price ~ accommodates + C(room_type) + C(neighbourhood_cleansed)",
        data=df
    ).fit(cov_type="HC3")

    # 7. Display results
    print("Listings used:", len(df))
    print("Room type baseline: Private room")
    print("Neighbourhood baseline:", baseline)
    print("R-squared:", round(model.rsquared, 4))

    print(model.summary())

    # 8. Save coefficients
    for term, coefficient in model.params.items():
        results.append({
            "city": city,
            "term": term,
            "coefficient": coefficient,
            "p_value": model.pvalues[term]
        })

# 9. Export all city results
results_df = pd.DataFrame(results)
results_df.to_csv("airbnb_regression_results.csv", index=False)

print("\nRegression results saved successfully!")