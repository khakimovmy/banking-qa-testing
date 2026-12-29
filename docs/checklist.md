# Banking Payment System — Checklist

## Smoke Testing

- [ ] API server is available.
- [ ] Swagger documentation is accessible.
- [ ] Database connection is established.
- [ ] Account list is accessible.

## Account Management

- [ ] Retrieve all accounts.
- [ ] Retrieve an existing account.
- [ ] Retrieve a non-existent account.
- [ ] Retrieve account balance.
- [ ] Verify account currency and status.

## Money Transfers

- [ ] Transfer between active accounts.
- [ ] Transfer with insufficient funds.
- [ ] Transfer from a blocked account.
- [ ] Transfer to a blocked account.
- [ ] Transfer from a closed account.
- [ ] Transfer to a closed account.
- [ ] Transfer between different currencies.
- [ ] Transfer to the same account.
- [ ] Transfer zero amount.
- [ ] Transfer negative amount.
- [ ] Transfer minimum valid amount.
- [ ] Transfer the entire available balance.
- [ ] Transfer with excessive decimal precision.
- [ ] Transfer with missing required fields.
- [ ] Transfer with invalid data types.
- [ ] Transfer with a non-existent sender.
- [ ] Transfer with a non-existent receiver.

## Transaction History

- [ ] Retrieve all transactions.
- [ ] Retrieve an existing transaction.
- [ ] Retrieve a non-existent transaction.

## Database Integrity

- [ ] Verify sender balance decreases correctly.
- [ ] Verify receiver balance increases correctly.
- [ ] Verify successful transaction record.
- [ ] Verify rejected transfers do not change balances.
- [ ] Verify rejected transfers do not create completed transactions.
- [ ] Verify conservation of total funds.
- [ ] Verify concurrent transfers do not cause negative balances.
