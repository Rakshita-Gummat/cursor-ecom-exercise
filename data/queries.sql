SELECT
    o.order_id,
    o.order_date,
    c.name AS customer_name,
    SUM(oi.quantity * oi.unit_price) AS total_amount,
    SUM(oi.quantity) AS total_items,
    AVG(r.rating) AS avg_rating_for_ordered_products
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN reviews r ON r.product_id = oi.product_id
GROUP BY o.order_id, o.order_date, c.name
ORDER BY o.order_date DESC, o.order_id DESC;  
limit 100; 