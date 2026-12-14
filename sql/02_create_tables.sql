-- =====================================================
-- BUSINESS SALES AND CUSTOMER PERFORMANCE ANALYSIS
-- FILE: 02_create_tables.sql
-- PURPOSE: CREATE ALL PROJECT TABLES
-- =====================================================

USE business_sales_analysis;


-- 1. CUSTOMERS TABLE

CREATE TABLE IF NOT EXISTS customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    city VARCHAR(50),
    state VARCHAR(50),
    registration_date DATE
);


-- 2. PRODUCTS TABLE

CREATE TABLE IF NOT EXISTS products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price DECIMAL(10,2),
    stock_quantity INT
);


-- 3. ORDERS TABLE

CREATE TABLE IF NOT EXISTS orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    order_status VARCHAR(30),
    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);


-- 4. ORDER ITEMS TABLE

CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT,
    unit_price DECIMAL(10,2),
    FOREIGN KEY (order_id)
        REFERENCES orders(order_id),
    FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);


-- DISPLAY ALL CREATED TABLES

SHOW TABLES;
