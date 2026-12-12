# Global Airbnb Market & Pricing Analytics

## Amsterdam Market Analysis

### 1. Project Overview

This project analyses Airbnb listing data from Amsterdam to understand the city's short-term rental market.

The analysis focuses on:
- Listing distribution across room types and neighbourhoods
- Pricing patterns and differences between room types
- Property availability
- Host activity and listing concentration
- Guest reviews and ratings
- Relationships between property capacity and pricing

### 2. Dataset Overview

The analysis uses publicly available listing data from Inside Airbnb.

| Metric | Value |
|---|---:|
| City | Amsterdam |
| Total listings | 10,612 |
| Original dataset columns | 90 |
| Cleaned dataset columns | 77 |
| Listings with available prices | 6,039 |
| Listings with missing prices | 4,573 |
| Duplicate listing IDs | 0 |

**Data preparation:** Fourteen entirely empty columns were removed. Missing values were retained rather than replaced with artificial values.

**Price Data Validation:** The dataset contains 10,612 listings, of which 6,039 have valid recorded prices. A total of 4,573 listings (43.1%) have missing prices. No zero or negative prices were identified. The median listing price is €285.25, while the average is €345.06. The 99th percentile is €1,173.02, and the maximum recorded price is €11,681. Valid high-priced listings were retained for the main analysis, with a separate outlier sensitivity analysis planned. Prices are treated as EUR, supported by the embedded currency field in an inspected listing; however, the original CSV displays a dollar symbol, so this formatting inconsistency is acknowledged.

### 3. Market Composition and Pricing

#### 3.1 Listing Distribution by Room Type

Amsterdam's Airbnb listings are heavily concentrated in entire homes and apartments.

| Room Type | Number of Listings |
|---|---:|
| Entire home/apt | 8,579 |
| Private room | 1,987 |
| Hotel room | 24 |
| Shared room | 22 |

**Business insight:** Entire homes and apartments dominate the market, suggesting that this property category represents the largest segment of the listings analysed.

#### 3.2 Pricing by Room Type

| Room Type | Median Price |
|---|---:|
| Entire home/apt | €332.00 |
| Hotel room | €190.00 |
| Private room | €176.10 |
| Shared room | €63.50 |

**Business insight:** Entire homes and apartments have the highest median listing price, while shared rooms have the lowest.

**Important limitation:** Hotel and shared room categories have very small sample sizes. Their median prices should therefore be interpreted cautiously.

### 4. Neighbourhood Analysis

#### 4.1 Neighbourhoods with the Most Listings

The top neighbourhoods by listing count are:

| Neighbourhood | Listings |
|---|---:|
| De Baarsjes - Oud-West | 1,836 |
| Centrum-West | 1,234 |
| De Pijp - Rivierenbuurt | 1,189 |
| Centrum-Oost | 964 |
| Zuid | 736 |

**Business insight:** Listing supply is concentrated in a relatively small number of neighbourhoods. De Baarsjes - Oud-West has the highest listing count in the dataset.

#### 4.2 Neighbourhoods with Higher Median Prices

| Neighbourhood | Median Price |
|---|---:|
| De Pijp - Rivierenbuurt | €333.75 |
| De Baarsjes - Oud-West | €319.00 |
| Zuid | €316.88 |
| Centrum-West | €290.91 |
| Westerpark | €287.80 |

Only neighbourhoods with at least 20 listings with recorded prices were considered.

**Business insight:** De Pijp - Rivierenbuurt has the highest median price among the neighbourhoods analysed. High listing volume and high median prices do not necessarily occur in the same order, so both measures are useful when comparing local markets.

### 5. Host Performance and Market Concentration

#### 5.1 Host Distribution

| Metric | Result |
|---|---:|
| Unique hosts | 9,231 |
| Hosts managing multiple listings | 604 |
| Listings managed by multi-listing hosts | 1,985 |
| Share of hosts with multiple listings | 6.5% |
| Share of listings managed by them | 18.7% |

**Business insight:** Although most hosts manage a single listing, a relatively small group of multi-listing hosts manages a notable share of the available listings.

This indicates that professional or larger-scale hosting activity is present in the Amsterdam market.

**Business implication:** Understanding the activity of multi-listing hosts can help identify market concentration and differences between individual and larger-scale operators.

### 6. Availability and Guest Satisfaction

#### 6.1 Listing Availability

| Metric | Result |
|---|---:|
| Average availability | 93.62 days |
| Median availability | 14 days |
| Minimum availability | 0 days |
| Maximum availability | 365 days |

**Business insight:** The average availability is considerably higher than the median. This suggests that some listings have substantially more available days than others.

**Important limitation:** Availability represents the number of days a listing is available for booking in the next 365 days. It does not represent actual occupancy or bookings.

#### 6.2 Guest Reviews and Ratings

| Metric | Result |
|---|---:|
| Average reviews per listing | 53.89 |
| Average guest rating | 4.85 / 5 |
| Listings with missing ratings | 1,002 |

**Business insight:** The average guest rating is high, indicating generally positive guest feedback among listings with recorded ratings.

Room-type rating averages:

| Room Type | Average Rating |
|---|---:|
| Entire home/apt | 4.87 |
| Hotel room | 4.78 |
| Private room | 4.76 |
| Shared room | 4.56 |

**Important limitation:** Hotel and shared room categories have very small listing counts, so their average ratings should be interpreted cautiously.

#### 6.3 Price and Availability Relationship

The correlation between listing price and availability was approximately **0.094**.

**Business insight:** This shows a very weak positive relationship between price and the number of available days. In this dataset, the two variables have little linear association.

**Limitation:** This relationship does not mean that price causes changes in availability.

### 7. Pricing and Accommodation Capacity

The analysis examined the relationship between listing prices and the number of guests a property can accommodate.

**Finding:** The chart compares listing prices across properties that accommodate different numbers of guests. The highest-priced listings were excluded from the chart to make the main price distribution easier to examine.

**Business insight:** Accommodation capacity is a useful factor to investigate when comparing listing prices. However, capacity alone does not explain pricing differences, as neighbourhood, property type and other factors may also influence prices.

### 8. Key Business Recommendations

Based on the Amsterdam listing analysis, the following recommendations can be considered:

1. **Focus on areas with high listing supply:** Study neighbourhoods with high listing counts and compare their pricing to understand local competition.

2. **Compare prices by room type:** Entire homes and apartments have the highest median prices in this dataset. Hosts can use room-type comparisons when reviewing their pricing strategies.

3. **Understand multi-listing hosts:** A small group of hosts manages a notable share of listings. Further analysis of these hosts could help understand market concentration.

4. **Consider guest feedback:** Guest ratings can help identify listing categories with stronger or weaker guest satisfaction.

5. **Evaluate availability carefully:** Availability data can help compare listing patterns, but it should not be treated as actual occupancy.

### 9. Data Limitations

- The analysis uses listing data from a specific data collection period.
- Prices are missing for 4,573 listings.
- Hotel and shared room categories have very small sample sizes.
- Availability does not indicate actual bookings or occupancy.
- Listing prices do not necessarily represent the final amount paid by guests.
- The analysis identifies patterns and relationships but does not prove cause and effect.

### 10. Conclusion

The Amsterdam analysis shows that the Airbnb market is dominated by entire homes and apartments, with noticeable differences in pricing across room types and neighbourhoods.

A relatively small group of multi-listing hosts manages a notable share of listings. Guest ratings are generally high, while listing availability varies considerably.

These findings provide a starting point for understanding the Amsterdam short-term rental market. The next stage of the project will compare Amsterdam with other international cities to identify similarities and differences across markets.