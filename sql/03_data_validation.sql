-- DV-001: Verify account balances
SELECT
    account_id,
    balance,
    currency
FROM accounts
WHERE account_id IN (101, 102)
ORDER BY account_id;

-- DV-002: Verify transaction record
SELECT
    transaction_id,
    sender_id,
    receiver_id,
    amount,
    status
FROM transactions
ORDER BY transaction_id;

-- DV-003: Verify conservation of funds
SELECT
    SUM(balance) AS total_balance,
    SUM(balance) = 7000000 AS test_passed
FROM accounts
WHERE account_id IN (101, 102);

-- DV-004: Verify no negative balances
SELECT *
FROM accounts
WHERE balance < 0;

-- DV-005: Verify balances after rejected transfers
SELECT
    account_id,
    balance,
    CASE account_id
        WHEN 101 THEN balance = 5000000
        WHEN 102 THEN balance = 2000000
        WHEN 103 THEN balance = 0
        WHEN 104 THEN balance = 1000000
        WHEN 105 THEN balance = 0
        WHEN 106 THEN balance = 100
    END AS test_passed
FROM accounts
ORDER BY account_id;

-- DV-006: Verify no transactions were created
SELECT
    COUNT(*) AS transaction_count,
    COUNT(*) = 0 AS test_passed
FROM transactions;

-- DV-007: Verify referential integrity
SELECT t.*
FROM transactions t
LEFT JOIN accounts s
    ON t.sender_id = s.account_id
LEFT JOIN accounts r
    ON t.receiver_id = r.account_id
WHERE s.account_id IS NULL
   OR r.account_id IS NULL;

-- DV-008: Verify concurrent transfer balances
SELECT
    account_id,
    balance
FROM accounts
WHERE account_id IN (101, 102)
ORDER BY account_id;

-- DV-009: Verify transaction count
SELECT
    COUNT(*) AS transaction_count,
    COUNT(*) = 1 AS test_passed
FROM transactions;

-- DV-010: Verify transaction rollback
SELECT
    account_id,
    balance,
    CASE account_id
        WHEN 101 THEN balance = 5000000
        WHEN 102 THEN balance = 2000000
    END AS test_passed
FROM accounts
WHERE account_id IN (101, 102);

-- DV-011: Verify no transaction was created
SELECT
    COUNT(*) AS transaction_count,
    COUNT(*) = 0 AS test_passed
FROM transactions;