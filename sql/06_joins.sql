-- =====================================================
-- BUSINESS SALES AND CUSTOMER PERFORMANCE ANALYSIS
-- PHASE 9: SQL JOIN ANALYSIS
-- =====================================================

USE business_sales_analysis;


-- 1. INNER JOIN: CUSTOMERS AND ORDERS

SELECT
    c.Customer_id,
    c.Customer_name,
    o.Order_id,
    o.Order_date,
    o.Order_status
FROM customers c
INNER JOIN orders o
ON c.Customer_id = o.Customer_id;


-- 2. INNER JOIN: PRODUCTS AND ORDER ITEMS

SELECT
    p.Product_id,
    p.Product_name,
    p.Category,
    oi.Quantity,
    oi.Unit_price
FROM products p
INNER JOIN order_items oi
ON p.Product_id = oi.Product_id;


-- 3. JOIN THREE TABLES: CUSTOMER ORDER DETAILS

SELECT
    c.Customer_name,
    o.Order_id,
    o.Order_date,
    o.Order_status,
    oi.Product_id,
    oi.Quantity,
    oi.Unit_price
FROM customers c
INNER JOIN orders o
ON c.Customer_id = o.Customer_id
INNER JOIN order_items oi
ON o.Order_id = oi.Order_id;


-- 4. JOIN THREE TABLES: PRODUCT SALES DETAILS

SELECT
    p.Product_name,
    p.Category,
    oi.Order_id,
    oi.Quantity,
    oi.Unit_price,
    (oi.Quantity * oi.Unit_price) AS Item_total
FROM products p
INNER JOIN order_items oi
ON p.Product_id = oi.Product_id;


-- 5. JOIN FOUR TABLES: COMPLETE SALES DETAILS

SELECT
    c.Customer_name,
    c.City,
    o.Order_id,
    o.Order_date,
    p.Product_name,
    p.Category,
    oi.Quantity,
    oi.Unit_price,
    (oi.Quantity * oi.Unit_price) AS Total_amount
FROM customers c
INNER JOIN orders o
ON c.Customer_id = o.Customer_id
INNER JOIN order_items oi
ON o.Order_id = oi.Order_id
INNER JOIN products p
ON oi.Product_id = p.Product_id;


-- 6. CUSTOMER-WISE TOTAL SALES

SELECT
    c.Customer_id,
    c.Customer_name,
    SUM(oi.Quantity * oi.Unit_price) AS Total_spending
FROM customers c
INNER JOIN orders o
ON c.Customer_id = o.Customer_id
INNER JOIN order_items oi
ON o.Order_id = oi.Order_id
GROUP BY c.Customer_id, c.Customer_name
ORDER BY Total_spending DESC;


-- 7. CITY-WISE SALES PERFORMANCE

SELECT
    c.City,
    SUM(oi.Quantity * oi.Unit_price) AS Total_revenue
FROM customers c
INNER JOIN orders o
ON c.Customer_id = o.Customer_id
INNER JOIN order_items oi
ON o.Order_id = oi.Order_id
GROUP BY c.City
ORDER BY Total_revenue DESC;


-- 8. PRODUCT-WISE QUANTITY SOLD

SELECT
    p.Product_name,
    SUM(oi.Quantity) AS Total_quantity_sold
FROM products p
INNER JOIN order_items oi
ON p.Product_id = oi.Product_id
GROUP BY p.Product_id, p.Product_name
ORDER BY Total_quantity_sold DESC;


-- 9. ORDER-WISE TOTAL AMOUNT

SELECT
    o.Order_id,
    c.Customer_name,
    SUM(oi.Quantity * oi.Unit_price) AS Order_amount
FROM orders o
INNER JOIN customers c
ON o.Customer_id = c.Customer_id
INNER JOIN order_items oi
ON o.Order_id = oi.Order_id
GROUP BY o.Order_id, c.Customer_name
ORDER BY Order_amount DESC;


-- 10. DELIVERED ORDERS WITH CUSTOMER DETAILS

SELECT
    c.Customer_name,
    o.Order_id,
    o.Order_date,
    o.Order_status
FROM customers c
INNER JOIN orders o
ON c.Customer_id = o.Customer_id
WHERE o.Order_status = 'Delivered'
ORDER BY o.Order_date DESC;
