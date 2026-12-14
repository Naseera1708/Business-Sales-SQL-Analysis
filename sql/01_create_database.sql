-- =====================================================
-- BUSINESS SALES AND CUSTOMER PERFORMANCE ANALYSIS
-- FILE: 01_create_database.sql
-- PURPOSE: CREATE THE PROJECT DATABASE
-- =====================================================

-- Create the database
CREATE DATABASE IF NOT EXISTS business_sales_analysis;

-- Select the database
USE business_sales_analysis;

-- Display the selected database
SELECT DATABASE() AS current_database;
