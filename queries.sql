-- Q1. How many products does each shop offer?
SELECT w.name AS website, COUNT(p.product_id) AS products
FROM website w
JOIN product p ON p.website_id = w.website_id
GROUP BY w.name
ORDER BY products DESC;

-- Q2. What is the cheapest, average and most expensive price in each category?
SELECT c.name AS category, w.currency,
       MIN(pr.price) AS cheapest,
       ROUND(AVG(pr.price), 2) AS average,
       MAX(pr.price) AS most_expensive
FROM category c
JOIN product p ON p.category_id = c.category_id
JOIN website w ON w.website_id = p.website_id
JOIN price pr ON pr.product_id = p.product_id
GROUP BY c.name, w.currency
ORDER BY average DESC;

-- Q3. Which are the 10 most expensive products, and where are they sold?
SELECT p.name, w.name AS website, MAX(pr.price) AS price, w.currency
FROM product p
JOIN website w ON w.website_id = p.website_id
JOIN price pr ON pr.product_id = p.product_id
GROUP BY p.product_id, p.name, w.name, w.currency
ORDER BY price DESC
LIMIT 10;

-- Q4. How many budget products (under 50 in the shop's currency) does each shop have?
SELECT w.name AS website, COUNT(DISTINCT p.product_id) AS budget_products
FROM product p
JOIN website w ON w.website_id = p.website_id
JOIN price pr ON pr.product_id = p.product_id
WHERE pr.price < 50
GROUP BY w.name
ORDER BY budget_products DESC;

-- Q5. Which products are the most popular (most reviews)?
SELECT p.name, c.name AS category, p.reviews
FROM product p
JOIN category c ON c.category_id = p.category_id
WHERE p.reviews IS NOT NULL
ORDER BY p.reviews DESC
LIMIT 10;

-- Q6. Which product types sell under a given keyword, and at what average price?
SELECT w.name AS website, COUNT(DISTINCT p.product_id) AS products,
       ROUND(AVG(pr.price), 2) AS avg_price
FROM product p
JOIN website w ON w.website_id = p.website_id
JOIN price pr ON pr.product_id = p.product_id
WHERE p.name LIKE '%hoodie%'
GROUP BY w.name
HAVING COUNT(DISTINCT p.product_id) > 0;

-- Q7. Did any prices change between crawls?
SELECT p.name, w.name AS website,
       COUNT(pr.price_id) AS times_checked,
       MIN(pr.price) AS lowest, MAX(pr.price) AS highest,
       MAX(pr.price) - MIN(pr.price) AS difference
FROM product p
JOIN website w ON w.website_id = p.website_id
JOIN price pr ON pr.product_id = p.product_id
GROUP BY p.product_id, p.name, w.name
HAVING COUNT(pr.price_id) > 1
ORDER BY difference DESC, times_checked DESC;
