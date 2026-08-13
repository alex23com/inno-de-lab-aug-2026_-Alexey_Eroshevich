SELECT o.item, COUNT(o.item ) AS count, AVG(o.amount ) AS avg_amount
FROM orders o
GROUP BY item
