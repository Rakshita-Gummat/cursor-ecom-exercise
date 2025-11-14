query = """
SELECT
  o.order_id,
  o.order_date,
  c.first_name || ' ' || c.last_name AS customer_name,
  o.total_amount,
  SUM(oi.quantity) AS total_items
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id, o.order_date, customer_name, o.total_amount
ORDER BY o.order_date DESC
LIMIT 10;
"""
