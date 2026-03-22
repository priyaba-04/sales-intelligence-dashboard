-- Total revenue
SELECT SUM(revenue) FROM sales_data;

-- Revenue by product
SELECT product, SUM(revenue)
FROM sales_data
GROUP BY product
ORDER BY SUM(revenue) DESC;

-- Revenue by region
SELECT region, SUM(revenue)
FROM sales_data
GROUP BY region;

-- Top 10 orders
SELECT *
FROM sales_data
ORDER BY revenue DESC
LIMIT 10;