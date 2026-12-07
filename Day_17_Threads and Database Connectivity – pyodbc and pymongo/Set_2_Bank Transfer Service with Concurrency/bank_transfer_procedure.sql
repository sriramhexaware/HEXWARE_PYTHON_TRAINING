
--USE hexaware;
--GO

--CREATE OR ALTER PROCEDURE usp_BankTransfer
--    @FromAccount INT,
--    @ToAccount INT,
--    @Amount DECIMAL(12,2),
--    @Status VARCHAR(200) OUTPUT
--AS
--BEGIN
--    SET NOCOUNT ON;

--    BEGIN TRY
--        BEGIN TRANSACTION;

--        IF @Amount <= 0
--            THROW 50001, 'Amount must be greater than zero.', 1;

--        IF @FromAccount = @ToAccount
--            THROW 50002, 'Cannot transfer to the same account.', 1;

--        -- Debit source account
--        UPDATE Accounts
--        SET Balance = Balance - @Amount
--        WHERE AccountID = @FromAccount
--          AND Balance >= @Amount;

--        IF @@ROWCOUNT = 0
--            THROW 50003, 'Insufficient balance or source account not found.', 1;

--        -- Credit destination account
--        UPDATE Accounts
--        SET Balance = Balance + @Amount
--        WHERE AccountID = @ToAccount;

--        IF @@ROWCOUNT = 0
--            THROW 50004, 'Destination account not found.', 1;

--        -- Record transfer
--        INSERT INTO TransferHistory
--            (FromAccount, ToAccount, Amount)
--        VALUES
--            (@FromAccount, @ToAccount, @Amount);

--        COMMIT TRANSACTION;

--        SET @Status = 'Transfer completed successfully.';
--    END TRY

--    BEGIN CATCH
--        IF @@TRANCOUNT > 0
--            ROLLBACK TRANSACTION;

--        SET @Status = ERROR_MESSAGE();
--    END CATCH
--END;
--GO


--DECLARE @Result VARCHAR(200);

--EXEC usp_BankTransfer
--    @FromAccount = 1001,
--    @ToAccount = 1002,
--    @Amount = 500,
--    @Status = @Result OUTPUT;

--SELECT @Result AS TransferStatus;

--DECLARE @Result VARCHAR(200);

--EXEC usp_BankTransfer
--    @FromAccount = 1001,
--    @ToAccount = 9999,
--    @Amount = 1000,
--    @Status = @Result OUTPUT;

--SELECT @Result AS TransferStatus;

--SELECT * FROM Accounts;