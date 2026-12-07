

CREATE TABLE Learners (
    LearnerID INT PRIMARY KEY,
    LearnerName VARCHAR(100) NOT NULL,
    Course VARCHAR(100) NOT NULL,
    Progress INT CHECK (Progress BETWEEN 0 AND 100)
);
GO

INSERT INTO Learners
    (LearnerID, LearnerName, Course, Progress)
VALUES
    (101, 'Arun', 'Python', 85),
    (102, 'Bala', 'Java', 70),
    (103, 'Charan', 'SQL Server', 95),
    (104, 'David', 'Python', 60),
    (105, 'Ezhil', 'Java', 80);
GO

CREATE OR ALTER VIEW vw_LearnerProgress
AS
SELECT
    LearnerID,
    LearnerName,
    Course,
    Progress
FROM Learners;
GO
