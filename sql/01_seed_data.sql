INSERT INTO customers (customer_id, full_name, email)
VALUES
    (1, 'Test Customer A', 'customer1@example.com'),
    (2, 'Test Customer B', 'customer2@example.com'),
    (3, 'Test Customer C', 'customer3@example.com'),
    (4, 'Test Customer D', 'customer4@example.com');

INSERT INTO accounts
    (account_id, customer_id, balance, currency, status)
VALUES
    (101, 1, 5000000.00, 'UZS', 'ACTIVE'),
    (102, 2, 2000000.00, 'UZS', 'ACTIVE'),
    (103, 3, 0.00, 'UZS', 'ACTIVE'),
    (104, 4, 1000000.00, 'UZS', 'BLOCKED'),
    (105, 1, 0.00, 'UZS', 'CLOSED'),
    (106, 2, 100.00, 'USD', 'ACTIVE');

SELECT setval(
    pg_get_serial_sequence('customers', 'customer_id'),
    (SELECT MAX(customer_id) FROM customers)
);

SELECT setval(
    pg_get_serial_sequence('accounts', 'account_id'),
    (SELECT MAX(account_id) FROM accounts)
);