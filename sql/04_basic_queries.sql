-- ==========================================
-- BUSINESS SALES AND CUSTOMER PERFORMANCE
-- PHASE 7: BASIC SQL QUERIES
-- ==========================================

USE business_sales_analysis;

-- 1. Display all customers
SELECT * FROM customers;

-- 2. Display all products
SELECT * FROM products;

-- 3. Display all orders
SELECT * FROM orders;

-- 4. Display all order items
SELECT * FROM order_items;

-- 5. Select specific customer details
SELECT customer_name, city, state
FROM customers;

-- 6. Find customers from Tamil Nadu
SELECT *
FROM customers
WHERE state = 'Tamil Nadu';

-- 7. Find products costing more than 5000
SELECT *
FROM products
WHERE price > 5000;

-- 8. Display products from highest to lowest price
SELECT *
FROM products
ORDER BY price DESC;

-- 9. Display orders in date order
SELECT *
FROM orders
ORDER BY order_date ASC;

-- 10. Display unique product categories
SELECT DISTINCT category
FROM products;

-- 11. Display the first five customers
SELECT *
FROM customers
LIMIT 5;

-- 12. Find delivered orders
SELECT *
FROM orders
WHERE order_status = 'Delivered';
