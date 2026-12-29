# Banking Payment System - Business Requirements

## Account Management

| ID | Requirement |
|---|---|
| BR-001 | The system shall return a list of bank accounts. |
| BR-002 | The system shall return account details by ID. |
| BR-003 | The system shall return the current account balance and currency. |
| BR-004 | Account balances shall never be negative. |

## Money Transfers

| ID | Requirement |
|---|---|
| BR-005 | Transfers shall be allowed only between existing accounts. |
| BR-006 | Both accounts must have ACTIVE status. |
| BR-007 | Both accounts must have the same currency. |
| BR-008 | The transfer amount must be greater than zero. |
| BR-009 | The sender must have sufficient funds. |
| BR-010 | Transfers to the same account shall be prohibited. |
| BR-011 | A successful transfer shall debit the sender and credit the receiver by the same amount. |
| BR-012 | A successful transfer shall create a COMPLETED transaction record. |
| BR-013 | Rejected transfers shall not modify account balances or create completed transactions. |
| BR-014 | Financial operations shall be atomic. |
| BR-015 | Transfer amounts shall support a maximum of two decimal places. |

## Transaction History

| ID | Requirement |
|---|---|
| BR-016 | The system shall return transaction history. |
| BR-017 | The system shall return transaction details by ID. |

## API Response Requirements

| ID | Requirement |
|---|---|
| BR-018 | Successful GET requests shall return HTTP 200. |
| BR-019 | Successful transfers shall return HTTP 201. |
| BR-020 | Business rule violations shall return HTTP 400. |
| BR-021 | Non-existent resources shall return HTTP 404. |
| BR-022 | Invalid request data shall return HTTP 422. |
| BR-023 | API responses shall be returned in JSON format. |
| BR-024 | Transfers exceeding the maximum supported receiver balance shall be rejected with HTTP 400 without modifying account balances. |