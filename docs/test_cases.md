# Banking Payment System — Test Cases

## General Preconditions

- API server is running.
- Database is available.
- Original seed data is restored before each independent test.
- Base URL: http://127.0.0.1:8000

## TC-001 — Successful Money Transfer

**Requirements:** BR-011, BR-012, BR-019  
**Priority:** Critical  
**Type:** Functional, Positive, Integration

**Test Data:**
- Sender ID: 101
- Receiver ID: 102
- Amount: 100000

**Steps:**
1. Retrieve sender and receiver balances.
2. Send POST request to /transfers.
3. Verify HTTP status and response body.
4. Retrieve updated account balances.
5. Verify transaction record in PostgreSQL.

**Expected Result:**
- HTTP 201 Created.
- Sender balance: 4900000.00 UZS.
- Receiver balance: 2100000.00 UZS.
- Transaction status: COMPLETED.
- Total funds remain unchanged.

**Actual Result:** Not executed  
**Status:** NOT RUN

## Additional Test Cases

For each transfer test, submit the specified request to POST /transfers and verify the response. For rejected transfers, also verify unchanged balances and no new completed transaction.

| ID | Scenario | Test Data | Expected Result |
|---|---|---|---|
| TC-002 | Insufficient funds | 103 → 102, amount: 100 | 400 |
| TC-003 | Blocked sender | 104 → 102, amount: 100 | 400 |
| TC-004 | Blocked receiver | 101 → 104, amount: 100 | 400 |
| TC-005 | Closed sender | 105 → 102, amount: 100 | 400 |
| TC-006 | Currency mismatch | 101 → 106, amount: 100 | 400 |
| TC-007 | Same account | 101 → 101, amount: 100 | 400 |
| TC-008 | Zero amount | 101 → 102, amount: 0 | 422 |
| TC-009 | Negative amount | 101 → 102, amount: -100 | 422 |
| TC-010 | Missing account | 999 → 102, amount: 100 | 404 |
| TC-011 | Minimum amount | 101 → 102, amount: 0.01 | 201 |
| TC-012 | Entire balance | 101 → 102, amount: 5000000 | 201, sender balance: 0 |
| TC-013 | Excessive precision | 101 → 102, amount: 0.001 | 422 |
| TC-014 | Invalid data type | Amount: "abc" | 422 |
| TC-015 | Missing amount | Amount field omitted | 422 |
| TC-016 | Account list | GET /accounts | 200, six accounts |
| TC-017 | Existing account | GET /accounts/101 | 200 |
| TC-018 | Missing account | GET /accounts/999 | 404 |
| TC-019 | Account balance | GET /accounts/101/balance | 200, correct balance |
| TC-020 | Transaction history | GET /transactions | 200 |
| TC-021 | Existing transaction | GET /transactions/{existing_id} | 200 |
| TC-022 | Missing transaction | GET /transactions/999999 | 404 |
| TC-023 | Health check | GET /health | 200, healthy |
| TC-024 | Closed receiver | 101 → 105, amount: 100 | 400 |
| TC-025 | Missing receiver | 101 → 999, amount: 100 | 404 |
| TC-026 | Concurrent transfers | Two simultaneous transfers of 3000000 from account 101 to 102 | One 201, one 400 |

For TC-021, create a successful transaction first and use its returned ID. For TC-026, verify that exactly one transfer succeeds and the sender balance is 2000000.

All test cases are initially NOT RUN.