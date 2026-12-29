# Banking Payment System — Test Summary Report

## 1. Project Objective

Verify the functionality, reliability and data integrity of a simulated banking payment system.

## 2. Testing Scope

- Account management
- Money transfers
- Transaction history
- REST API validation
- Database integrity
- Web interface
- Concurrent transactions
- Transaction rollback

## 3. Testing Metrics

| Metric | Result |
|---|---:|
| Designed API test cases | 28 |
| Web test cases | 10 |
| SQL validation scenarios | 11 |
| Automated regression requests | 24 |
| Executed regression assertions | 60 |
| Passed regression assertions | 60 |
| Failed regression assertions | 0 |
| Regression pass rate | 100% |

## 4. Defect Summary

| ID | Description | Severity | Status |
|---|---|---|---|
| BUG-001 | Receiver balance overflow causes HTTP 500 | Major | Fixed |
| BUG-002 | Empty amount displays raw validation error | Minor | Fixed |

## 5. Testing Tools

Postman, Newman, PostgreSQL, SQL, pgAdmin, Jira, Chrome DevTools, Swagger/OpenAPI, Python Requests, Docker, Docker Compose and GitHub Actions.

## 6. Risks and Limitations

- Authentication and authorization are outside the project scope.
- External payment integrations are not tested.
- Performance and security testing are not included.
- Special test scenarios require separate database preparation.
- The automated regression suite does not cover every documented requirement.

## 7. Conclusion

The automated regression suite successfully completed 24 requests and 60 assertions with zero failures. The project demonstrates practical experience in test design, API testing, database validation, defect management, regression testing and test automation.

The results apply to the educational test environment and do not establish production readiness.