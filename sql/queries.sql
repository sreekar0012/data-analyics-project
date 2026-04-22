-- Transport Data Analytics System: Analysis Queries

USE transport_analytics_db;

-- 1. Top accident-prone cities
-- Identifies the cities with the highest volume of accidents.
SELECT 
    city_name, 
    COUNT(*) as total_accidents
FROM accident_data
GROUP BY city_name
ORDER BY total_accidents DESC
LIMIT 10;

-- 2. High-risk time periods
-- Aggregates accidents by the engineered Time Category to find risk peaks.
SELECT 
    time_category, 
    COUNT(*) as total_accidents,
    SUM(fatalities) as total_fatalities
FROM accident_data
GROUP BY time_category
ORDER BY total_accidents DESC;

-- 3. Fatality rate analysis
-- Calculates the percentage of accidents that resulted in at least one fatality.
SELECT 
    accident_severity,
    COUNT(*) AS total_incidents,
    SUM(CASE WHEN fatalities > 0 THEN 1 ELSE 0 END) AS fatal_incidents,
    ROUND((SUM(CASE WHEN fatalities > 0 THEN 1 ELSE 0 END) / COUNT(*)) * 100, 2) AS fatality_rate_percentage
FROM accident_data
GROUP BY accident_severity;

-- 4. Alcohol-related accidents percentage
-- Compares alcohol involvement overall and how it impacts severe accidents.
SELECT 
    alcohol_involvement, 
    COUNT(*) AS incident_count,
    ROUND((COUNT(*) * 100.0 / (SELECT COUNT(*) FROM accident_data)), 2) AS percentage_of_total_accidents,
    SUM(fatalities) as related_fatalities
FROM accident_data
GROUP BY alcohol_involvement;

-- 5. Impact of weather on accident severity scores
-- Uses the engineered Severity Score to rank dangerous weather conditions.
SELECT 
    weather_conditions,
    COUNT(*) as incident_count,
    ROUND(AVG(severity_score), 2) as avg_severity_score
FROM accident_data
GROUP BY weather_conditions
ORDER BY avg_severity_score DESC;
