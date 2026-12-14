-- =====================================================
-- PROJECT: BUSINESS SALES AND CUSTOMER PERFORMANCE ANALYSIS
-- DATABASE: business_sales_analysis
-- FILE: 03_import_data.sql
-- =====================================================

USE business_sales_analysis;


-- =====================================================
-- 1. INSERT CUSTOMER DATA (20 RECORDS)
-- =====================================================

INSERT INTO customers
(customer_id, customer_name, email, city, state, registration_date)
VALUES
(1, 'Aarav Sharma', 'aarav@gmail.com', 'Chennai', 'Tamil Nadu', '2025-01-10'),
(2, 'Priya Kumar', 'priya@gmail.com', 'Bangalore', 'Karnataka', '2025-01-15'),
(3, 'Rahul Verma', 'rahul@gmail.com', 'Hyderabad', 'Telangana', '2025-02-01'),
(4, 'Ananya Reddy', 'ananya@gmail.com', 'Chennai', 'Tamil Nadu', '2025-02-12'),
(5, 'Arjun Patel', 'arjun@gmail.com', 'Mumbai', 'Maharashtra', '2025-02-20'),
(6, 'Meera Nair', 'meera@gmail.com', 'Kochi', 'Kerala', '2025-03-05'),
(7, 'Karthik Raj', 'karthik@gmail.com', 'Coimbatore', 'Tamil Nadu', '2025-03-11'),
(8, 'Divya Singh', 'divya@gmail.com', 'Delhi', 'Delhi', '2025-03-18'),
(9, 'Vikram Das', 'vikram@gmail.com', 'Kolkata', 'West Bengal', '2025-04-02'),
(10, 'Sneha Rao', 'sneha@gmail.com', 'Bangalore', 'Karnataka', '2025-04-10'),
(11, 'Aditya Joshi', 'aditya@gmail.com', 'Pune', 'Maharashtra', '2025-04-15'),
(12, 'Kavya Menon', 'kavya@gmail.com', 'Chennai', 'Tamil Nadu', '2025-05-01'),
(13, 'Rohan Gupta', 'rohan@gmail.com', 'Jaipur', 'Rajasthan', '2025-05-08'),
(14, 'Ishita Bose', 'ishita@gmail.com', 'Kolkata', 'West Bengal', '2025-05-17'),
(15, 'Manoj Kumar', 'manoj@gmail.com', 'Madurai', 'Tamil Nadu', '2025-06-02'),
(16, 'Pooja Shah', 'pooja@gmail.com', 'Ahmedabad', 'Gujarat', '2025-06-12'),
(17, 'Sanjay Rao', 'sanjay@gmail.com', 'Hyderabad', 'Telangana', '2025-06-20'),
(18, 'Nithya Krishnan', 'nithya@gmail.com', 'Chennai', 'Tamil Nadu', '2025-07-01'),
(19, 'Varun Mehta', 'varun@gmail.com', 'Mumbai', 'Maharashtra', '2025-07-15'),
(20, 'Anjali Das', 'anjali@gmail.com', 'Bhubaneswar', 'Odisha', '2025-08-05');


-- =====================================================
-- 2. INSERT PRODUCT DATA (15 RECORDS)
-- =====================================================

INSERT INTO products
(product_id, product_name, category, price, stock_quantity)
VALUES
(101, 'Laptop', 'Electronics', 55000.00, 25),
(102, 'Smartphone', 'Electronics', 25000.00, 40),
(103, 'Wireless Mouse', 'Accessories', 800.00, 100),
(104, 'Keyboard', 'Accessories', 1500.00, 75),
(105, 'Office Chair', 'Furniture', 7500.00, 30),
(106, 'Study Table', 'Furniture', 6000.00, 20),
(107, 'Headphones', 'Electronics', 2500.00, 60),
(108, 'Smart Watch', 'Electronics', 4500.00, 35),
(109, 'T Shirt', 'Clothing', 700.00, 120),
(110, 'Jeans', 'Clothing', 1800.00, 80),
(111, 'Running Shoes', 'Footwear', 3500.00, 45),
(112, 'Backpack', 'Accessories', 1200.00, 90),
(113, 'Water Bottle', 'Home and Kitchen', 500.00, 150),
(114, 'Air Conditioner', 'Home Appliances', 32000.00, 15),
(115, 'Refrigerator', 'Home Appliances', 28000.00, 18);


-- =====================================================
-- 3. INSERT ORDER DATA (40 RECORDS)
-- =====================================================

INSERT INTO orders
(order_id, customer_id, order_date, order_status)
VALUES
(1001, 1, '2025-08-01', 'Delivered'),
(1002, 2, '2025-08-03', 'Delivered'),
(1003, 3, '2025-08-05', 'Delivered'),
(1004, 4, '2025-08-08', 'Shipped'),
(1005, 5, '2025-08-10', 'Delivered'),
(1006, 6, '2025-08-12', 'Delivered'),
(1007, 7, '2025-08-15', 'Pending'),
(1008, 8, '2025-08-18', 'Delivered'),
(1009, 9, '2025-08-20', 'Delivered'),
(1010, 10, '2025-08-22', 'Shipped'),
(1011, 11, '2025-09-01', 'Delivered'),
(1012, 12, '2025-09-03', 'Delivered'),
(1013, 13, '2025-09-05', 'Pending'),
(1014, 14, '2025-09-08', 'Delivered'),
(1015, 15, '2025-09-10', 'Delivered'),
(1016, 16, '2025-09-12', 'Shipped'),
(1017, 17, '2025-09-15', 'Delivered'),
(1018, 18, '2025-09-18', 'Delivered'),
(1019, 19, '2025-09-20', 'Pending'),
(1020, 20, '2025-09-22', 'Delivered'),
(1021, 1, '2025-10-01', 'Delivered'),
(1022, 2, '2025-10-03', 'Delivered'),
(1023, 3, '2025-10-05', 'Shipped'),
(1024, 4, '2025-10-08', 'Delivered'),
(1025, 5, '2025-10-10', 'Delivered'),
(1026, 6, '2025-10-12', 'Pending'),
(1027, 7, '2025-10-15', 'Delivered'),
(1028, 8, '2025-10-18', 'Delivered'),
(1029, 9, '2025-10-20', 'Shipped'),
(1030, 10, '2025-10-22', 'Delivered'),
(1031, 11, '2025-11-01', 'Delivered'),
(1032, 12, '2025-11-03', 'Delivered'),
(1033, 13, '2025-11-05', 'Shipped'),
(1034, 14, '2025-11-08', 'Delivered'),
(1035, 15, '2025-11-10', 'Delivered'),
(1036, 16, '2025-11-12', 'Pending'),
(1037, 17, '2025-11-15', 'Delivered'),
(1038, 18, '2025-11-18', 'Delivered'),
(1039, 19, '2025-11-20', 'Shipped'),
(1040, 20, '2025-11-22', 'Delivered');


-- =====================================================
-- 4. INSERT DATA INTO ORDER_ITEMS TABLE
-- TOTAL RECORDS: 60
-- =====================================================

INSERT INTO order_items
(order_item_id, order_id, product_id, quantity, unit_price)
VALUES
(1,1001,101,1,55000.00),
(2,1001,103,2,800.00),
(3,1002,102,1,25000.00),
(4,1002,107,1,2500.00),
(5,1003,105,1,7500.00),
(6,1003,112,2,1200.00),
(7,1004,104,2,1500.00),
(8,1004,109,3,700.00),
(9,1005,108,1,4500.00),
(10,1005,111,1,3500.00),
(11,1006,106,1,6000.00),
(12,1006,113,4,500.00),
(13,1007,101,1,55000.00),
(14,1008,110,2,1800.00),
(15,1008,103,1,800.00),
(16,1009,114,1,32000.00),
(17,1010,107,2,2500.00),
(18,1010,112,1,1200.00),
(19,1011,115,1,28000.00),
(20,1011,104,1,1500.00),
(21,1012,102,2,25000.00),
(22,1012,109,2,700.00),
(23,1013,105,1,7500.00),
(24,1014,108,2,4500.00),
(25,1014,103,3,800.00),
(26,1015,111,1,3500.00),
(27,1015,113,2,500.00),
(28,1016,101,1,55000.00),
(29,1017,106,2,6000.00),
(30,1017,112,2,1200.00),
(31,1018,107,1,2500.00),
(32,1018,110,1,1800.00),
(33,1019,114,1,32000.00),
(34,1020,115,1,28000.00),
(35,1020,104,2,1500.00),
(36,1021,102,1,25000.00),
(37,1021,103,2,800.00),
(38,1022,105,1,7500.00),
(39,1022,109,2,700.00),
(40,1023,108,1,4500.00),
(41,1024,101,1,55000.00),
(42,1024,107,2,2500.00),
(43,1025,111,2,3500.00),
(44,1025,112,1,1200.00),
(45,1026,106,1,6000.00),
(46,1027,113,3,500.00),
(47,1027,103,2,800.00),
(48,1028,114,1,32000.00),
(49,1029,110,2,1800.00),
(50,1030,115,1,28000.00),
(51,1031,102,1,25000.00),
(52,1031,104,2,1500.00),
(53,1032,108,1,4500.00),
(54,1033,105,1,7500.00),
(55,1034,101,1,55000.00),
(56,1035,109,3,700.00),
(57,1036,107,2,2500.00),
(58,1037,111,1,3500.00),
(59,1038,106,1,6000.00),
(60,1039,114,1,32000.00);


-- =====================================================
-- END OF DATA INSERTION SCRIPT
-- =====================================================