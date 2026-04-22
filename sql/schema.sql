-- Database Schema for Transport Data Analytics System

CREATE DATABASE IF NOT EXISTS transport_analytics_db;
USE transport_analytics_db;

-- Table mapping the Cleaned and Feature-Engineered Dataset
CREATE TABLE IF NOT EXISTS accident_data (
    accident_id INT AUTO_INCREMENT PRIMARY KEY,
    state_name VARCHAR(100),
    city_name VARCHAR(100),
    accident_year INT,
    accident_month VARCHAR(20),
    day_of_week VARCHAR(20),
    time_of_day VARCHAR(20),
    accident_severity VARCHAR(50),
    vehicles_involved INT,
    vehicle_type VARCHAR(100),
    casualties INT,
    fatalities INT,
    weather_conditions VARCHAR(100),
    road_type VARCHAR(100),
    road_condition VARCHAR(100),
    lighting_conditions VARCHAR(100),
    traffic_control VARCHAR(100),
    speed_limit INT,
    driver_age FLOAT,
    driver_gender VARCHAR(20),
    driver_license_status VARCHAR(50),
    alcohol_involvement VARCHAR(20),
    location_details VARCHAR(255),
    
    -- Engineered Features
    hour_of_day INT,
    age_group VARCHAR(50),
    time_category VARCHAR(50),
    severity_score INT
);

-- Indexing for faster aggregation queries
CREATE INDEX idx_city ON accident_data(city_name);
CREATE INDEX idx_severity ON accident_data(accident_severity);
CREATE INDEX idx_year ON accident_data(accident_year);
