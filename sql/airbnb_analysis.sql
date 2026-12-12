-- =============================================
-- PROJECT: GLOBAL AIRBNB MARKET & PRICING ANALYTICS
-- CITIES: AMSTERDAM, PARIS, BANGKOK
-- DATABASE: airbnb_analytics
-- =============================================


-- SECTION 1: DATABASE SETUP

CREATE DATABASE IF NOT EXISTS airbnb_analytics;
USE airbnb_analytics;

SELECT DATABASE();


-- SECTION 2: CREATE AMSTERDAM LISTINGS TABLE

CREATE TABLE IF NOT EXISTS amsterdam_listings (
    id BIGINT PRIMARY KEY,
    host_id BIGINT,
    neighbourhood VARCHAR(150),
    latitude DECIMAL(10,7),
    longitude DECIMAL(10,7),
    property_type VARCHAR(150),
    room_type VARCHAR(100),
    accommodates INT,
    bedrooms DECIMAL(5,2),
    beds DECIMAL(5,2),
    price_local DECIMAL(12,2),
    currency VARCHAR(3),
    minimum_nights INT,
    maximum_nights INT,
    availability_365 INT,
    number_of_reviews INT,
    review_scores_rating DECIMAL(4,2),
    estimated_revenue_l365d DECIMAL(14,2)
);

-- =============================================
-- SECTION 3: DATA VALIDATION
-- =============================================

-- 3.1 Total number of listings

SELECT COUNT(*) AS total_listings
FROM amsterdam_listings;


-- 3.2 Check unique listing IDs

SELECT COUNT(DISTINCT id) AS unique_listings
FROM amsterdam_listings;


-- 3.3 Check missing values

SELECT
    SUM(price_local IS NULL) AS missing_prices,
    SUM(neighbourhood IS NULL) AS missing_neighbourhoods,
    SUM(review_scores_rating IS NULL) AS missing_ratings,
    SUM(bedrooms IS NULL) AS missing_bedrooms
FROM amsterdam_listings;


-- 3.4 Check invalid prices

SELECT
    SUM(price_local <= 0) AS invalid_prices,
    SUM(price_local IS NULL) AS missing_prices,
    SUM(price_local IS NULL OR price_local <= 0) AS invalid_or_missing_prices
FROM amsterdam_listings;

-- =============================================
-- SECTION 4: ROOM TYPE ANALYSIS
-- =============================================

-- 4.1 Distribution of listings by room type

SELECT
    room_type,
    COUNT(*) AS total_listings
FROM amsterdam_listings
GROUP BY room_type
ORDER BY total_listings DESC;


-- 4.2 Price comparison by room type

SELECT
    room_type,
    COUNT(*) AS priced_listings,
    ROUND(AVG(price_local), 2) AS average_price,
    ROUND(MIN(price_local), 2) AS minimum_price,
    ROUND(MAX(price_local), 2) AS maximum_price
FROM amsterdam_listings
WHERE price_local > 0
GROUP BY room_type
ORDER BY average_price DESC;

-- =============================================
-- SECTION 5: NEIGHBOURHOOD ANALYSIS
-- =============================================

-- 5.1 Top 10 neighbourhoods by listing count

SELECT
    neighbourhood,
    COUNT(*) AS total_listings
FROM amsterdam_listings
WHERE neighbourhood IS NOT NULL
GROUP BY neighbourhood
ORDER BY total_listings DESC
LIMIT 10;


-- 5.2 Average price by neighbourhood

SELECT
    neighbourhood,
    COUNT(*) AS priced_listings,
    ROUND(AVG(price_local), 2) AS average_price
FROM amsterdam_listings
WHERE neighbourhood IS NOT NULL
  AND price_local > 0
GROUP BY neighbourhood
HAVING COUNT(price_local) >= 20
ORDER BY average_price DESC
LIMIT 10;

-- =============================================
-- SECTION 6: HOST PERFORMANCE ANALYSIS
-- =============================================

-- 6.1 Total number of unique hosts

SELECT
    COUNT(DISTINCT host_id) AS total_hosts
FROM amsterdam_listings;


-- 6.2 Hosts managing multiple listings

SELECT
    host_id,
    COUNT(*) AS total_listings
FROM amsterdam_listings
WHERE host_id IS NOT NULL
GROUP BY host_id
HAVING COUNT(*) > 1
ORDER BY total_listings DESC;


-- 6.3 Top 10 hosts by listing count

SELECT
    host_id,
    COUNT(*) AS total_listings
FROM amsterdam_listings
WHERE host_id IS NOT NULL
GROUP BY host_id
ORDER BY total_listings DESC
LIMIT 10;

-- =============================================
-- SECTION 7: AVAILABILITY ANALYSIS
-- =============================================

-- 7.1 Overall availability

SELECT
    ROUND(AVG(availability_365), 2) AS average_availability,
    MIN(availability_365) AS minimum_availability,
    MAX(availability_365) AS maximum_availability
FROM amsterdam_listings;


-- 7.2 Availability by room type

SELECT
    room_type,
    ROUND(AVG(availability_365), 2) AS average_availability,
    COUNT(*) AS total_listings
FROM amsterdam_listings
GROUP BY room_type
ORDER BY average_availability DESC;

-- =============================================
-- SECTION 8: REVIEW & GUEST SATISFACTION ANALYSIS
-- =============================================

-- 8.1 Overall review performance

SELECT
    COUNT(review_scores_rating) AS listings_with_ratings,
    ROUND(AVG(review_scores_rating), 2) AS average_rating,
    MIN(review_scores_rating) AS minimum_rating,
    MAX(review_scores_rating) AS maximum_rating
FROM amsterdam_listings;


-- 8.2 Average rating by room type

SELECT
    room_type,
    COUNT(review_scores_rating) AS rated_listings,
    ROUND(AVG(review_scores_rating), 2) AS average_rating
FROM amsterdam_listings
GROUP BY room_type
ORDER BY average_rating DESC;


-- 8.3 Listings with the most reviews

SELECT
    id,
    neighbourhood,
    room_type,
    number_of_reviews
FROM amsterdam_listings
ORDER BY number_of_reviews DESC
LIMIT 10;

-- =============================================
-- SECTION 9: HOST CONCENTRATION ANALYSIS
-- =============================================

SELECT
    COUNT(*) AS total_listings,
    SUM(host_listing_count > 1) AS multi_host_listings,
    ROUND(
        SUM(host_listing_count > 1) * 100.0 / COUNT(*), 2
    ) AS multi_host_listing_percentage
FROM (
    SELECT
        id,
        COUNT(*) OVER (PARTITION BY host_id) AS host_listing_count
    FROM amsterdam_listings
    WHERE host_id IS NOT NULL
) AS host_data;

-- =============================================
-- SECTION 10: MEDIAN PRICE ANALYSIS
-- =============================================

WITH ranked_prices AS (
    SELECT
        room_type,
        price_local,
        ROW_NUMBER() OVER (
            PARTITION BY room_type
            ORDER BY price_local
        ) AS price_rank,
        COUNT(*) OVER (
            PARTITION BY room_type
        ) AS total_prices
    FROM amsterdam_listings
    WHERE price_local > 0
)
SELECT
    room_type,
    ROUND(AVG(price_local), 2) AS median_price
FROM ranked_prices
WHERE price_rank IN (
    FLOOR((total_prices + 1) / 2),
    FLOOR((total_prices + 2) / 2)
)
GROUP BY room_type
ORDER BY median_price DESC;


-- PARIS LISTINGS TABLE
USE airbnb_analytics;

CREATE TABLE IF NOT EXISTS paris_listings LIKE amsterdam_listings;

-- BANGKOK LISTINGS TABLE
CREATE TABLE IF NOT EXISTS bangkok_listings LIKE amsterdam_listings;

-- VERIFY BANGKOK DATA

SELECT COUNT(*) AS total_listings
FROM bangkok_listings;

SELECT COUNT(*) AS valid_price_listings
FROM bangkok_listings
WHERE price_local > 0;

SELECT COUNT(*) AS invalid_or_missing_prices
FROM bangkok_listings
WHERE price_local IS NULL OR price_local <= 0;

SELECT currency, COUNT(*) AS listing_count
FROM bangkok_listings
GROUP BY currency;

SELECT COUNT(DISTINCT id) AS unique_listings
FROM bangkok_listings;

-- VERIFY PARIS DATA
SELECT COUNT(*) FROM paris_listings;

-- CHECK VALID PRICES
SELECT COUNT(*) FROM paris_listings
WHERE price_local > 0;

-- CHECK MISSING OR INVALID PRICES
SELECT COUNT(*) AS invalid_or_missing_prices
FROM paris_listings
WHERE price_local IS NULL OR price_local <= 0;

-- CHECK CURRENCY
SELECT currency, COUNT(*)
FROM paris_listings
GROUP BY currency;

-- CHECK UNIQUE IDS
SELECT COUNT(DISTINCT id) FROM paris_listings;

-- CHECK MISSING NEIGHBOURHOODS
SELECT COUNT(*) FROM paris_listings
WHERE neighbourhood IS NULL;

-- =============================================
-- SECTION 11: THREE-CITY COMPARATIVE ANALYSIS
-- =============================================

WITH all_city_prices AS (

    SELECT 'Amsterdam' AS city, currency, room_type, price_local
    FROM amsterdam_listings
    WHERE price_local > 0

    UNION ALL

    SELECT 'Paris', currency, room_type, price_local
    FROM paris_listings
    WHERE price_local > 0

    UNION ALL

    SELECT 'Bangkok', currency, room_type, price_local
    FROM bangkok_listings
    WHERE price_local > 0
),

ranked_prices AS (
    SELECT
        city,
        currency,
        room_type,
        price_local,

        ROW_NUMBER() OVER (
            PARTITION BY city, room_type
            ORDER BY price_local
        ) AS price_rank,

        COUNT(*) OVER (
            PARTITION BY city, room_type
        ) AS listing_count

    FROM all_city_prices
)

SELECT
    city,
    currency,
    room_type,
    MAX(listing_count) AS listing_count,
    ROUND(AVG(price_local), 2) AS median_price

FROM ranked_prices

WHERE price_rank IN (
    FLOOR((listing_count + 1) / 2),
    FLOOR((listing_count + 2) / 2)
)

GROUP BY city, currency, room_type
ORDER BY city, median_price DESC;