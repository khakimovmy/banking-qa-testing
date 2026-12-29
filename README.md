# Banking Payment System — QA Portfolio

[![Banking QA Pipeline](https://github.com/khakimovmy/banking-qa-testing/actions/workflows/qa-pipeline.yml/badge.svg)](https://github.com/khakimovmy/banking-qa-testing/actions)

## Project Overview

A practical QA engineering portfolio project focused on testing a simulated banking payment system, including money transfers, account balances, transaction history, API validation and database integrity.

The project demonstrates the software testing lifecycle, from requirements analysis and test design to defect reporting, regression testing and continuous integration.

## Testing Results

| Metric | Result |
|---|---:|
| Designed API test cases | 28 |
| Web test cases | 10 |
| SQL validation scenarios | 11 |
| Automated regression requests | 24 |
| Passed regression assertions | 60/60 |
| Regression assertion pass rate | 100% |
| Failed regression assertions | 0 |

## Technology Stack

| Category | Technologies |
|---|---|
| API Testing | Postman, Newman, Swagger/OpenAPI, REST API, HTTP, JSON |
| Database | PostgreSQL, SQL, pgAdmin, SQLAlchemy |
| Backend | Python, FastAPI, Pydantic, Uvicorn |
| Frontend | HTML, CSS, JavaScript |
| Web Testing | Chrome DevTools |
| Defect Tracking | Jira |
| Concurrent Testing | Python Requests, ThreadPoolExecutor |
| Containerization | Docker, Docker Compose |
| Continuous Integration | GitHub Actions, YAML |
| Test Reporting | Newman HTMLExtra |
| Version Control | Git, GitHub |
| Development Tools | PyCharm, Node.js, npm |

## Testing Types

- Manual and Functional Testing
- Smoke and Regression Testing
- Integration Testing
- API and Database Testing
- Positive and Negative Testing
- Boundary Value Analysis
- Equivalence Partitioning
- Decision Table Testing
- Concurrency Testing
- Transaction Rollback and Atomicity Testing
- Responsive and UI Testing
- Fault Injection

## Test Documentation

- [Business Requirements](docs/business_requirements.md)
- [Test Plan](docs/test_plan.md)
- [Checklist](docs/checklist.md)
- [API Test Cases](docs/test_cases.md)
- [Web Test Cases](docs/web_test_cases.md)
- [Requirements Traceability Matrix](docs/traceability_matrix.md)
- [Bug Reports](docs/bug_reports/)
- [SQL Validation Scripts](sql/)
- [Postman Collections](postman/)
- [Test Reports and Evidence](reports/)

## Defect Investigation

| ID | Defect | Severity |
|---|---|---|
| BUG-001 | Receiver balance overflow causes HTTP 500 | Major |
| BUG-002 | Empty transfer amount displays raw validation error | Minor |

The project demonstrates defect reproduction, reporting, root cause investigation, bug fixing, retesting and regression testing.

## Regression Test Evidence

![Postman Regression Results](reports/postman_run_01.jpg)

[Newman HTML Report](reports/regression_report.html)

## Getting Started

Prerequisites: Git, Docker and Docker Compose.

```bash
git clone https://github.com/khakimovmy/banking-qa-testing.git
cd banking-qa-testing

docker compose up -d --build
docker compose exec app python init_db.py
docker compose exec app python seed_db.py
```

Initialize seed data only once for a fresh database.

- Web Interface: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- REST API: http://localhost:8000/accounts

## Running Automated Regression Tests

Install Newman and HTMLExtra Reporter:

```bash
npm install -g newman newman-reporter-htmlextra
```

Restore test data:

```bash
docker compose exec app python reset_db.py
```

Execute regression tests:

```bash
newman run postman/banking_regression.postman_collection.json -e postman/local.postman_environment.json -r "cli,htmlextra" --reporter-htmlextra-export reports/regression_report.html
```

## Continuous Integration

GitHub Actions automates:

1. Application and database container startup.
2. Database initialization and test data preparation.
3. API regression testing.
4. HTML test report generation.
5. Test artifact upload.
6. Environment cleanup.

## Limitations

This is an educational banking simulation using fictional data. Authentication, authorization, external payment integrations and production deployment are outside the project scope.

Special database failure, concurrency and boundary scenarios require separate execution.

## Author

Mukhammadyusuf Khakimov

Computer Science Student | Junior QA Engineer Portfolio