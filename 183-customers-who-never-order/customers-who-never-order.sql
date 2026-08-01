# Write your MySQL query statement below
SELECT name AS Customers
FROM Customers c
WHERE NOT EXISTS (
    SELECT *
    FROM Orders o
    WHERE c.id = o.customerid
);