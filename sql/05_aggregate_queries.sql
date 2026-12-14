-- =================================================
-- BUSINESS SALES AND CUSTOMER PERFORMANCE ANALYSIS
-- PHASE 8: AGGREGATE SQL QUERIES
-- =================================================

USE business_sales_analysis;


-- 1. COUNT TOTAL CUSTOMERS

SELECT COUNT(*) AS Total_customers
FROM customers;


-- 2. COUNT TOTAL PRODUCTS

SELECT COUNT(*) AS Total_products
FROM products;


-- 3. COUNT TOTAL ORDERS

SELECT COUNT(*) AS Total_orders
FROM orders;


-- 4. CALCULATE TOTAL QUANTITY SOLD

SELECT SUM(Quantity) AS Total_quantity_sold
FROM order_items;


-- 5. CALCULATE TOTAL SALES REVENUE

SELECT SUM(Quantity * Unit_price) AS Total_revenue
FROM order_items;


-- 6. CALCULATE AVERAGE PRODUCT PRICE

SELECT AVG(Price) AS Average_product_price
FROM products;


-- 7. FIND THE HIGHEST PRODUCT PRICE

SELECT MAX(Price) AS Highest_product_price
FROM products;


-- 8. FIND THE LOWEST PRODUCT PRICE

SELECT MIN(Price) AS Lowest_product_price
FROM products;


-- 9. COUNT ORDERS BY ORDER STATUS

SELECT Order_status,
       COUNT(*) AS Total_orders
FROM orders
GROUP BY Order_status;


-- 10. CALCULATE REVENUE BY PRODUCT

SELECT p.Product_name,
       SUM(oi.Quantity * oi.Unit_price) AS Total_revenue
FROM products p
JOIN order_items oi
ON p.Product_id = oi.Product_id
GROUP BY p.Product_name
ORDER BY Total_revenue DESC;


-- 11. CALCULATE REVENUE BY PRODUCT CATEGORY

SELECT p.Category,
       SUM(oi.Quantity * oi.Unit_price) AS Total_revenue
FROM products p
JOIN order_items oi
ON p.Product_id = oi.Product_id
GROUP BY p.Category
ORDER BY Total_revenue DESC;


-- 12. COUNT ORDERS BY MONTH

SELECT MONTH(Order_date) AS Order_month,
       COUNT(*) AS Total_orders
FROM orders
GROUP BY MONTH(Order_date)
ORDER BY Order_month;


-- 13. FIND TOTAL SALES FOR EACH ORDER

SELECT Order_id,
       SUM(Quantity * Unit_price) AS Order_total
FROM order_items
GROUP BY Order_id
ORDER BY Order_total DESC;
