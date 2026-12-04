SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_data;

SELECT
    SUM(quantity) AS total_quantity
FROM sales_data;
SELECT
    product,
    SUM(quantity) AS total_quantity,
    SUM(quantity * unit_price * (1 - discount_percent / 100.0)) AS total_sales
FROM sales_data
GROUP BY product
ORDER BY total_sales DESC;

SELECT
    category,
    SUM(quantity) AS total_quantity,
    SUM(quantity * unit_price * (1 - discount_percent / 100.0)) AS total_sales
FROM sales_data
GROUP BY category
ORDER BY total_sales DESC;

SELECT
    city,
    SUM(quantity * unit_price * (1 - discount_percent / 100.0)) AS total_sales
FROM sales_data
GROUP BY city
ORDER BY total_sales DESC;
