-- Run these queries after importing data/ecommerce_sales.csv
-- into a SQL table named ecommerce_sales.

-- 1. Overall business KPIs
SELECT
    SUM(revenue) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(quantity) AS units_sold,
    AVG(revenue) AS average_line_revenue
FROM ecommerce_sales;

-- 2. Revenue by product category
SELECT category, SUM(revenue) AS total_revenue
FROM ecommerce_sales
GROUP BY category
ORDER BY total_revenue DESC;

-- 3. Monthly revenue trend
SELECT
    strftime('%Y-%m', order_date) AS month,
    SUM(revenue) AS monthly_revenue
FROM ecommerce_sales
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;

-- 4. Top 10 products
SELECT product, SUM(revenue) AS total_revenue
FROM ecommerce_sales
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 10;

-- 5. Highest-value customers
SELECT customer_id, SUM(revenue) AS customer_spend,
       COUNT(DISTINCT order_id) AS order_count
FROM ecommerce_sales
GROUP BY customer_id
ORDER BY customer_spend DESC
LIMIT 10;

-- 6. Payment method performance
SELECT payment_method, COUNT(DISTINCT order_id) AS orders,
       SUM(revenue) AS revenue
FROM ecommerce_sales
GROUP BY payment_method
ORDER BY revenue DESC;
