-- Providers per city
SELECT City, COUNT(*) AS total_providers FROM providers GROUP BY City;

-- Receivers per city
SELECT City, COUNT(*) AS total_receivers FROM receivers GROUP BY City;

-- Top provider types by quantity
SELECT p.Type, SUM(f.Quantity) AS total_qty
FROM food_listings f
JOIN providers p ON f.Provider_ID = p.Provider_ID
GROUP BY p.Type
ORDER BY total_qty DESC;

-- Contact info of providers in a city
SELECT Name, Contact, Address FROM providers WHERE City = ?;

-- Receivers with most claims
SELECT r.Name, COUNT(c.Claim_ID) AS claim_count
FROM claims c
JOIN receivers r ON c.Receiver_ID = r.Receiver_ID
GROUP BY r.Name
ORDER BY claim_count DESC;

-- Total quantity available
SELECT SUM(Quantity) AS total_qty FROM food_listings;

-- City with most listings
SELECT Location, COUNT(*) AS listings
FROM food_listings
GROUP BY Location
ORDER BY listings DESC;

-- Most common food types
SELECT Food_Type, COUNT(*) AS count
FROM food_listings
GROUP BY Food_Type
ORDER BY count DESC;

-- Claims per food item
SELECT f.Food_Name, COUNT(c.Claim_ID) AS claims
FROM food_listings f
LEFT JOIN claims c ON f.Food_ID = c.Food_ID
GROUP BY f.Food_Name;

-- Provider with most completed claims
SELECT p.Name, SUM(CASE WHEN c.Status='Completed' THEN 1 ELSE 0 END) AS completed
FROM providers p
JOIN food_listings f ON p.Provider_ID=f.Provider_ID
JOIN claims c ON f.Food_ID=c.Food_ID
GROUP BY p.Name
ORDER BY completed DESC;

-- Claim status breakdown
SELECT Status, COUNT(*) AS count FROM claims GROUP BY Status;

-- Avg quantity claimed per receiver
SELECT r.Name, AVG(f.Quantity) AS avg_qty
FROM claims c
JOIN receivers r ON c.Receiver_ID=r.Receiver_ID
JOIN food_listings f ON c.Food_ID=f.Food_ID
GROUP BY r.Name;

-- Most claimed meal type
SELECT f.Meal_Type, COUNT(c.Claim_ID) AS claims
FROM food_listings f
JOIN claims c ON f.Food_ID=c.Food_ID
GROUP BY f.Meal_Type
ORDER BY claims DESC;

-- Total donated per provider
SELECT p.Name, SUM(f.Quantity) AS donated
FROM providers p
JOIN food_listings f ON p.Provider_ID=f.Provider_ID
GROUP BY p.Name
ORDER BY donated DESC;

-- Items expiring soon
SELECT Food_Name, Quantity, Expiry_Date
FROM food_listings
WHERE date(Expiry_Date) <= date('now', '+3 days');
