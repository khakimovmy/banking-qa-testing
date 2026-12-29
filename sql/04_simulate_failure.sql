CREATE OR REPLACE FUNCTION simulate_transaction_failure()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'Simulated database failure';
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER test_transaction_failure
BEFORE INSERT ON transactions
FOR EACH ROW
EXECUTE FUNCTION simulate_transaction_failure();