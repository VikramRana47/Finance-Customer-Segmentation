USE Finance_Customer_Segmentation;

SELECT * FROM Customers
LIMIT 10;
SELECT
    COUNT(*) AS Total_Customers,
    ROUND(AVG(Age), 2) AS Average_Age,
    ROUND(AVG(Annual_Income), 2) AS Average_Annual_Income,
    MIN(Age) AS Youngest_Customer,
    MAX(Age) AS Oldest_Customer
FROM Customers;
SELECT
    Gender,
    COUNT(*) AS Total_Customers
FROM Customers
GROUP BY Gender;
SELECT
    City,
    COUNT(*) AS Total_Customers
FROM Customers
GROUP BY City
ORDER BY Total_Customers DESC;
SELECT
    Employment_Status,
    COUNT(*) AS Total_Customers
FROM Customers
GROUP BY Employment_Status
ORDER BY Total_Customers DESC;
SELECT
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Transaction_Amount,
    ROUND(AVG(Amount), 2) AS Average_Transaction_Amount,
    MIN(Amount) AS Minimum_Transaction,
    MAX(Amount) AS Maximum_Transaction
FROM Transactions;
SELECT
    Transaction_Type,
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Amount,
    ROUND(AVG(Amount), 2) AS Average_Amount
FROM Transactions
GROUP BY Transaction_Type
ORDER BY Total_Transactions DESC;
SELECT
    Payment_Mode,
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Amount,
    ROUND(AVG(Amount), 2) AS Average_Amount
FROM Transactions
GROUP BY Payment_Mode
ORDER BY Total_Transactions DESC;
SELECT
    DATE_FORMAT(Transaction_Date, '%Y-%m') AS Transaction_Month,
    COUNT(*) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Amount
FROM Transactions
GROUP BY DATE_FORMAT(Transaction_Date, '%Y-%m')
ORDER BY Transaction_Month;
SELECT
    c.Customer_ID,
    c.City,
    c.Annual_Income,
    COUNT(t.Transaction_ID) AS Total_Transactions,
    ROUND(SUM(t.Amount), 2) AS Total_Spending
FROM Customers c
JOIN Transactions t
    ON c.Customer_ID = t.Customer_ID
GROUP BY
    c.Customer_ID,
    c.City,
    c.Annual_Income
ORDER BY Total_Spending DESC
LIMIT 10;
SELECT
    Loan_Status,
    COUNT(*) AS Total_Loans,
    ROUND(SUM(Loan_Amount), 2) AS Total_Loan_Amount,
    ROUND(AVG(Interest_Rate), 2) AS Average_Interest_Rate
FROM Loans
GROUP BY Loan_Status
ORDER BY Total_Loans DESC;
SELECT
    Loan_Status,
    COUNT(*) AS Total_Loans,
    ROUND(SUM(Outstanding_Balance), 2) AS Total_Outstanding_Balance,
    ROUND(AVG(Outstanding_Balance), 2) AS Average_Outstanding_Balance,
    SUM(Late_Payment_Count) AS Total_Late_Payments
FROM Loans
GROUP BY Loan_Status
ORDER BY Total_Outstanding_Balance DESC;
SELECT
    Account_Type,
    COUNT(*) AS Total_Accounts,
    ROUND(SUM(Account_Balance), 2) AS Total_Balance,
    ROUND(AVG(Account_Balance), 2) AS Average_Balance
FROM Accounts
GROUP BY Account_Type
ORDER BY Total_Accounts DESC;
SELECT
    c.Customer_ID,
    c.City,
    c.Employment_Status,
    l.Loan_Amount,
    l.Outstanding_Balance,
    l.Loan_Status,
    l.Late_Payment_Count
FROM Customers c
JOIN Loans l
    ON c.Customer_ID = l.Customer_ID
ORDER BY l.Outstanding_Balance DESC
LIMIT 10;
SELECT
    c.Customer_ID,
    c.City,
    c.Employment_Status,
    a.Account_Type,
    a.Account_Balance
FROM Customers c
JOIN Accounts a
    ON c.Customer_ID = a.Customer_ID
ORDER BY a.Account_Balance DESC
LIMIT 10;
SELECT
    Customer_ID,
    Account_Type,
    Account_Balance
FROM Accounts
WHERE Account_Balance > (
    SELECT AVG(Account_Balance)
    FROM Accounts
)
ORDER BY Account_Balance DESC
LIMIT 10;
WITH CustomerSpending AS (
    SELECT
        Customer_ID,
        COUNT(Transaction_ID) AS Total_Transactions,
        SUM(Amount) AS Total_Spending
    FROM Transactions
    GROUP BY Customer_ID
)
SELECT
    Customer_ID,
    Total_Transactions,
    ROUND(Total_Spending, 2) AS Total_Spending
FROM CustomerSpending
ORDER BY Total_Spending DESC
LIMIT 10;
SELECT
    Customer_ID,
    COUNT(Transaction_ID) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Spending,
    RANK() OVER (ORDER BY SUM(Amount) DESC) AS Customer_Rank
FROM Transactions
GROUP BY Customer_ID
ORDER BY Customer_Rank
LIMIT 10;
SELECT
    Customer_ID,
    COUNT(Transaction_ID) AS Total_Transactions,
    ROUND(SUM(Amount), 2) AS Total_Spending
FROM Transactions
GROUP BY Customer_ID
HAVING COUNT(Transaction_ID) > 25
ORDER BY Total_Transactions DESC;
SELECT 'Customers' AS Table_Name, COUNT(*) AS Total_Records
FROM Customers

UNION ALL

SELECT 'Transactions', COUNT(*)
FROM Transactions

UNION ALL

SELECT 'Loans', COUNT(*)
FROM Loans

UNION ALL

SELECT 'Accounts', COUNT(*)
FROM Accounts;