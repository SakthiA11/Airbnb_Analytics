# Airbnb Pricing Analytics: A Comparative Study of Three Cities

## Project Overview

This project analyses Airbnb listing prices across Amsterdam, Paris and Bangkok using publicly available data from Inside Airbnb.

The main objective is to understand how listing prices vary by room type, neighbourhood and accommodation capacity, and to examine how these patterns differ across the three cities.

The analysis uses Python for data cleaning and exploration, MySQL for querying and validation, and Excel for dashboards. I also used statistical analysis to study pricing relationships and check how high-priced listings affect average prices.

## Key Findings

- Amsterdam had a median listing price of €285.25, compared with €218 in Paris.
- In all three cities, listings with higher accommodation capacity generally had higher median prices.
- The average price was higher than the median in all three cities, showing the influence of high-priced listings on the average.
- The 99th-percentile sensitivity analysis showed that removing the upper 1% of prices for comparison reduced average prices more noticeably than median prices.

## Key Findings

- Amsterdam had a median listing price of €285.25, compared with €218 in Paris.
- In all three cities, listings with higher accommodation capacity generally had higher median prices.
- The average price was higher than the median in all three cities, showing the influence of high-priced listings on the average.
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
- **Accommodation Capacity:** Examining how prices vary with the number of guests a listing can accommodate.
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

The 99th percentile was calculated separately for each city. Average and median prices were compared before and after excluding prices above this threshold. This helped examine how high-priced listings influence the results.

**2. Regression Analysis**

A log-price regression model was used to examine the relationship between listing prices, accommodation capacity, room type and neighbourhood.

Private room was used as the reference category for room type. The most common neighbourhood in each city was used as the neighbourhood reference category.

## Dashboards

Excel was used to create separate dashboards for Amsterdam, Paris and Bangkok.

Each dashboard presents key metrics, pricing patterns and findings through charts and summary tables.

A separate comparative dashboard brings together the main results from all three cities.

## Project Structure

```text
Airbnb_Analytics/
│
├── README.md
├── airbnb_analysis_backup.py
├── check_bangkok.py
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
├── data/
│   ├── raw/
│   │   ├── listings.csv
│   │   ├── paris_listings.csv
│   │   ├── bangkok_listings.csv
│   │   └── listings (3).csv.gz
│   │
│   ├── mysql_exports/
│   │   ├── amsterdam_mysql.csv
│   │   ├── paris_mysql.csv
│   │   └── bangkok_mysql.csv
│   │
│   ├── listings_cleaned.csv
│   ├── paris_listings_cleaned.csv
│   ├── bangkok_listings_cleaned.csv
│   ├── amsterdam_dashboard.csv
│   ├── paris_dashboard.csv
│   └── bangkok_dashboard.csv
│
├── dashboards/
│   ├── Amsterdam/
│   ├── Paris/
│   ├── Bangkok/
│   └── City_Comparison/
│
├── summary_tables/
│
├── charts/
│
├── dashboard_screenshots/
│
└── docs/
    └── amsterdam_business_insights.md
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
6. Open the Excel dashboard files to view the results.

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
