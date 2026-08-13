SELECT order_id, item, amount, customer_id
FROM orders o
WHERE o.amount > 1000