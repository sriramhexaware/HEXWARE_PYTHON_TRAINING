

CREATE OR ALTER PROCEDURE usp_PlaceOrder
    @CustomerName VARCHAR(100),
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;

    BEGIN TRY

        BEGIN TRANSACTION;

        -- Validate quantity
        IF @Quantity <= 0
        BEGIN
            THROW 50001, 'Quantity must be greater than zero.', 1;
        END;

        -- Check product existence
        IF NOT EXISTS
        (
            SELECT 1
            FROM Products
            WHERE ProductID = @ProductID
        )
        BEGIN
            THROW 50002, 'Product does not exist.', 1;
        END;

        -- Reduce stock only when sufficient stock exists
        UPDATE Products
        SET Stock = Stock - @Quantity
        WHERE ProductID = @ProductID
          AND Stock >= @Quantity;

        IF @@ROWCOUNT = 0
        BEGIN
            THROW 50003, 'Insufficient stock available.', 1;
        END;

        -- Create order
        INSERT INTO Orders
        (CustomerName, ProductID, Quantity, OrderStatus)
        VALUES
        (@CustomerName, @ProductID, @Quantity, 'Confirmed');

        COMMIT TRANSACTION;

        PRINT 'Order placed successfully!';

    END TRY

    BEGIN CATCH

        IF XACT_STATE() <> 0
        BEGIN
            ROLLBACK TRANSACTION;
        END;

        THROW;

    END CATCH
END;
GO
