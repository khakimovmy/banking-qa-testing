DROP TRIGGER IF EXISTS test_transaction_failure
ON transactions;

DROP FUNCTION IF EXISTS simulate_transaction_failure();