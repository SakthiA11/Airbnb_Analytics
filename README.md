# Airbnb Pricing Analytics: A Comparative Study of Three Cities

## Project Overview

This project analyses Airbnb listing prices across Amsterdam, Paris and Bangkok using publicly available data from Inside Airbnb.

The main objective is to understand how listing prices vary by room type, neighbourhood and accommodation capacity, and to examine how these patterns differ across the three cities.

The analysis uses Python for data cleaning and exploration, MySQL for querying and validation, and Excel for dashboards. I also used statistical analysis to study pricing relationships and check how high-priced listings affect average prices.

## Key Findings

- Amsterdam had a median listing price of €285.25, compared with €218 in Paris.
- **Average vs. Median:** Average prices were €345.06 in Amsterdam, €337.20 in Paris and THB 2,910.87 in Bangkok, all higher than their respective medians. This indicates that high-priced listings influence average prices.
- **Accommodation Capacity:** Median prices generally increased with guest capacity across all three cities, with the highest medians in the 7+ guest category.
- **Room Type:** Entire homes had higher median prices than private rooms in all three cities. The entire-home price premium was 88.5% in Amsterdam, 43.1% in Paris and 30.3% in Bangkok.
- The 99th-percentile sensitivity analysis showed that removing the upper 1% of prices for comparison reduced average prices more noticeably than median prices.

## Dataset & Data Source

The data was obtained from [Inside Airbnb](https://insideairbnb.com/get-the-data/), a public source of Airbnb listing information.

The project covers three cities:

- Amsterdam
- Paris
- Bangkok

The datasets contain listing details such as price, room type, neighbourhood, accommodation capacity, availability and guest ratings.

The analysis uses the September 2026 data snapshot. Only listings with valid prices (greater than zero) were included in the main pricing analysis.

The original datasets were kept separate from the cleaned datasets.

The dataset snapshots used were dated 16 September 2026 for Amsterdam and Paris, and 22 September 2026 for Bangkok.

## Data Credit & Licence

Data source: [Inside Airbnb](https://insideairbnb.com/get-the-data/)

The datasets used in this project are made available under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence.

Inside Airbnb is credited as the original data source. The analysis and visualisations in this project are my own work.

The original dataset files are not included in this repository. Please download them directly from Inside Airbnb.

## Why These Three Cities?

Amsterdam and Paris provide a comparison between two European Airbnb markets. Bangkok was included to add a city from a different region and examine how pricing patterns vary in a different market.

Using these three cities makes it possible to study similarities and differences in room types, accommodation capacity and neighbourhood pricing.

## Data Cleaning & Preparation

Python and Pandas were used to prepare the datasets for analysis.

The main preparation steps included:

- Removing columns that contained no data.
- Checking missing values and duplicate listing IDs.
- Converting listing prices into numeric values.
- Excluding listings with missing, zero or negative prices from price analysis.
- Standardising column names and preparing separate datasets for MySQL and Excel.
- Keeping each city's data separate for individual analysis and comparison.

## Exploratory Data Analysis

The analysis focused on understanding pricing patterns across different listing categories.

The main areas explored were:

- **Room Type:** Comparing listing counts and median prices across room types.
- **Neighbourhood:** Identifying areas with higher median listing prices.
- **Accommodation Capacity:** Median prices generally increased with guest capacity across all three cities, with the highest medians in the 7+ guest category.
- **Price Distribution:** Studying the distribution of listing prices and the difference between average and median prices.
- **Availability and Reviews:** Exploring listing availability and guest ratings.

## SQL Analysis

MySQL was used to store and analyse the cleaned listing data for all three cities.

The SQL analysis included:

- Checking total records, duplicate IDs and missing values.
- Analysing prices by room type and neighbourhood.
- Examining host activity and listing availability.
- Using Common Table Expressions (CTEs) and window functions.
- Calculating median prices and comparing room types across the three cities.

## Statistical Analysis

Two additional analyses were performed using Python.

**1. Outlier Sensitivity Analysis**

The analysis used listings with valid positive prices in each city. Prices above each city's 99th-percentile threshold were excluded for the sensitivity comparison, so the trimmed samples are about 1% smaller than the valid-listing counts shown. The average fell by 5.5% in Amsterdam, 13.7% in Paris and 24.0% in Bangkok, while the median changed by less than 1% in every city. High-priced listings therefore have a much larger influence on the average than on the median.

| City | Valid listings | 99th-percentile threshold | Average before | Average after | Median before | Median after |
|---|---:|---:|---:|---:|---:|---:|
| Amsterdam | 6,039 | €1,173.02 | €345.06 | €326.10 | €285.25 | €284.00 |
| Paris | 43,537 | €1,871.64 | €337.20 | €291.11 | €218.00 | €216.05 |
| Bangkok | 28,663 | THB 18,541.33 | THB 2,910.87 | THB 2,211.51 | THB 1,601.33 | THB 1,599.00 |

**2. Regression Analysis**

A log-price regression model was used to examine the relationship between listing prices, accommodation capacity, room type and neighbourhood.

Private room was used as the reference category for room type. The most common neighbourhood in each city was used as the neighbourhood reference category.

The models had R² values of 0.4958 for Amsterdam, 0.4003 for Paris and 0.4306 for Bangkok, indicating how much variation in log listing prices was explained by the included variables.

## Limitations

- Prices are listed (asking) prices on the snapshot date, not prices guests actually paid.
- Snapshots differ slightly by city (16 September 2026 for Amsterdam and Paris, 22 September 2026 for Bangkok), so results describe one point in time.
- Prices are in local currency (EUR for Amsterdam and Paris, THB for Bangkok). Cities are compared through relative patterns, not raw price levels.
- `availability_365` shows how many days a listing is available for booking. It is not occupancy.
- Correlation and regression results show associations, not causes. Room type and accommodation capacity are related, so individual coefficients should be interpreted with care.
- Listings with missing, zero or negative prices were excluded from price analysis (4,573 in Amsterdam, 33,612 in Paris and 2,259 in Bangkok, which is 43.1%, 43.6% and 7.3% of each city's total listings, respectively). Price results therefore describe listings with a valid price and may not represent all listings in the city.
- Average ratings are calculated using listings with available rating data only.
- Hosts with many listings were not controlled for and may influence the results.

## Dashboards

Excel was used to create separate dashboards for Amsterdam, Paris and Bangkok.

Each dashboard presents key metrics, pricing patterns and findings through charts and summary tables.

A separate comparative dashboard brings together the main results from all three cities.

## Project Structure

```text
Airbnb_Analytics/
│
├── README.md
├── .gitignore
├── amsterdam_business_insights.md
│
├── python/
│   ├── airbnb_analysis.py
│   ├── paris_analysis.py
│   ├── bangkok_analysis.py
│   ├── outlier_sensitivity.py
│   └── airbnb_regression.py
│
├── sql/
│   ├── airbnb_analysis.sql
│   └── airbnb_analysis_workbench.sql
│
├── dashboards/
│   ├── amsterdam/
│   ├── paris/
│   ├── bangkok/
│   └── city_comparison/
│
├── summary_tables/
│
├── charts/
│
└── dashboard_screenshots/
```

## How to Run

1. Clone or download this repository.
2. Download the required city datasets from [Inside Airbnb](https://insideairbnb.com/get-the-data/).
3. Install the required Python libraries:

```bash
pip install pandas matplotlib seaborn openpyxl statsmodels
```

4. Run the Python scripts to clean and analyse the datasets.
5. Use the SQL files to run the queries in MySQL Workbench.
6. Open the Excel dashboard files to view the results. The dataset file paths and MySQL database connection may need to be adjusted for your local setup.

## Dashboard Screenshots

### Amsterdam
![Amsterdam Dashboard](dashboard_screenshots/amsterdam_dashboard.png)
![Amsterdam Business Insights](dashboard_screenshots/amsterdam_insights.png)

### Paris
![Paris Dashboard](dashboard_screenshots/paris_dashboard.png)
![Paris Business Insights](dashboard_screenshots/paris_insights.png)

### Bangkok
![Bangkok Dashboard](dashboard_screenshots/bangkok_dashboard.png)
![Bangkok Business Insights](dashboard_screenshots/bangkok_insights.png)
