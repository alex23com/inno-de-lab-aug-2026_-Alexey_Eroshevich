SELECT s.status ,  c.first_name, c.last_name
FROM shippings s
JOIN customers c on s.customer = c.customer_id