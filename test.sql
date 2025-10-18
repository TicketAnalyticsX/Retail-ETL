-- SQLite
SELECT product_category, SUM(revenue) AS total_revenue
FROM fact_sales
GROUP BY product_category
ORDER BY total_revenue DESC
LIMIT 10;
