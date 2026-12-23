USE superstore;

-- 1. Total sales, profit and orders
SELECT ROUND(SUM(sales),2) AS total_sales,
       ROUND(SUM(profit),2) AS total_profit,
       COUNT(DISTINCT order_id) AS total_orders
FROM orders;

-- 2. Sales and profit margin by region
SELECT region, ROUND(SUM(sales),2) AS sales,
       ROUND(SUM(profit)/SUM(sales)*100,2) AS margin_pct
FROM orders
GROUP BY region
ORDER BY sales DESC;

-- 3. Sub-categories making a loss
SELECT sub_category, ROUND(SUM(profit),2) AS profit
FROM orders
GROUP BY sub_category
HAVING SUM(profit) < 0
ORDER BY profit;

-- 4. Top 3 products by sales in each category
WITH product_sales AS (
  SELECT category, product_name, SUM(sales) AS sales
  FROM orders
  GROUP BY category, product_name
), ranked AS (
  SELECT *, RANK() OVER (PARTITION BY category ORDER BY sales DESC) AS rnk
  FROM product_sales
)
SELECT category, product_name, ROUND(sales,2) AS sales
FROM ranked
WHERE rnk <= 3;