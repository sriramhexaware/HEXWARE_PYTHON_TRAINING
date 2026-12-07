CREATE TABLE Products
(
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100) NOT NULL,
    Price DECIMAL(10,2) NOT NULL,
    Stock INT NOT NULL
);

CREATE TABLE Orders
(
    OrderID INT IDENTITY(1,1) PRIMARY KEY,
    CustomerName VARCHAR(100) NOT NULL,
    ProductID INT NOT NULL,
    Quantity INT NOT NULL,
    OrderStatus VARCHAR(30) NOT NULL DEFAULT 'Pending',
    OrderDate DATETIME DEFAULT GETDATE(),

    CONSTRAINT FK_Orders_Products
    FOREIGN KEY (ProductID)
    REFERENCES Products(ProductID)
);

INSERT INTO Products
(ProductID, ProductName, Price, Stock)
VALUES
(101, 'Laptop', 55000, 10),
(102, 'Keyboard', 1500, 25),
(103, 'Mouse', 800, 30),
(104, 'Monitor', 12000, 5),
(105, 'Headphones', 2500, 15);


SELECT * FROM Products;

SELECT * FROM Orders;