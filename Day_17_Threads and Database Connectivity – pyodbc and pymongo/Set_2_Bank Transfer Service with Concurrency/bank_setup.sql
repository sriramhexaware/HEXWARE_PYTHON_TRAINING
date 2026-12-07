
-- Accounts table
IF OBJECT_ID('Accounts', 'U') IS NULL
BEGIN
    CREATE TABLE Accounts
    (
        AccountID INT PRIMARY KEY,
        AccountHolder VARCHAR(100) NOT NULL,
        Balance DECIMAL(12,2) NOT NULL
            CHECK (Balance >= 0)
    );
END;
GO

-- Transfer history table
IF OBJECT_ID('TransferHistory', 'U') IS NULL
BEGIN
    CREATE TABLE TransferHistory
    (
        TransferID INT IDENTITY(1,1) PRIMARY KEY,
        FromAccount INT NOT NULL,
        ToAccount INT NOT NULL,
        Amount DECIMAL(12,2) NOT NULL,
        TransferDate DATETIME DEFAULT GETDATE(),

        FOREIGN KEY (FromAccount)
            REFERENCES Accounts(AccountID),

        FOREIGN KEY (ToAccount)
            REFERENCES Accounts(AccountID),

        CHECK (Amount > 0),
        CHECK (FromAccount <> ToAccount)
    );
END;
GO

-- Insert sample accounts only if they don't exist
IF NOT EXISTS (
    SELECT 1 FROM Accounts WHERE AccountID = 1001
)
BEGIN
    INSERT INTO Accounts
    VALUES (1001, 'Sriram', 10000);
END;

IF NOT EXISTS (
    SELECT 1 FROM Accounts WHERE AccountID = 1002
)
BEGIN
    INSERT INTO Accounts
    VALUES (1002, 'Arun', 5000);
END;
GO

-- Verify accounts
SELECT * FROM Accounts;

-- Verify transfer history
SELECT * FROM TransferHistory;
GO
