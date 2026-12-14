-- =====================================================
-- BUSINESS SALES AND CUSTOMER PERFORMANCE ANALYSIS
-- FILE: 02_create_tables.sql
-- PURPOSE: CREATE ALL PROJECT TABLES
-- =====================================================

USE business_sales_analysis;


-- 1. CUSTOMERS TABLE

CREATE TABLE IF NOT EXISTS customers (
    Customer_id INT PRIMARY KEY,
    Customer_name VARCHAR(100) NOT NULL,
    Email VARCHAR(100),
    City VARCHAR(50),
    State VARCHAR(50),
    Registration_date DATE
);


-- 2. PRODUCTS TABLE

CREATE TABLE IF NOT EXISTS products (
    Product_id INT PRIMARY KEY,
    Product_name VARCHAR(100) NOT NULL,
    Category VARCHAR(50),
    Price DECIMAL(10,2),
    Stock_quantity INT
);


-- 3. ORDERS TABLE

CREATE TABLE IF NOT EXISTS orders (
    Order_id INT PRIMARY KEY,
    Customer_id INT,
    Order_date DATE,
    Order_status VARCHAR(30),
    FOREIGN KEY (Customer_id)
        REFERENCES customers(Customer_id)
);


-- 4. ORDER ITEMS TABLE

CREATE TABLE IF NOT EXISTS order_items (
    Order_item_id INT PRIMARY KEY,
    Order_id INT,
    Product_id INT,
    Quantity INT,
    Unit_price DECIMAL(10,2),
    FOREIGN KEY (Order_id)
        REFERENCES orders(Order_id),
    FOREIGN KEY (Product_id)
        REFERENCES products(Product_id)
);


-- DISPLAY ALL CREATED TABLES

SHOW TABLES;
