SELECT c.country, COUNT(c.country) as count
FROM customers c
GROUP BY c.country
