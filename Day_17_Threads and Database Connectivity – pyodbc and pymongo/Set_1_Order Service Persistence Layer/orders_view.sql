

CREATE OR ALTER VIEW vw_order_summary
AS
SELECT
    o.OrderID,
    o.CustomerName,
    p.ProductName,
    o.Quantity,
    p.Price,
    (o.Quantity * p.Price) AS TotalAmount,
    o.OrderStatus,
    o.OrderDate
FROM Orders o
INNER JOIN Products p
    ON o.ProductID = p.ProductID;
GO

-- Verify the view
SELECT * FROM vw_order_summary;
GO
