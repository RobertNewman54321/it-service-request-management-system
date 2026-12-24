# Software Testing Plan

## 1. Purpose

The purpose of this testing plan is to verify that the IT Service Request Management System
meets its function and non-functional requirments.

## 2. Testing Objectives

- Verify that application features behave as expected.
- Ensure database records are accurate and consistent.
- Validate user input and error handling.
- Identify defects before release.
- Prevent regressions during future development.

## 3. Testing Environment

| Component | Technology |
| --- | --- |
| Programming Language | Python 3.14 |
| Web Framework | Flask |
| Database | SQLite |
| Testing Framework | pytest |
| Continuous Integration | GitHub Actions |
| Browsers | Chrome, Edge, Firefox |

## 4. Testing Strategy

### 4.1 Unit Testing

Individual functions will be tested independently, including input validation and data processing.

### 4.2 Integration Testing

Flask routes and database operations will be tested together using the Flask test client and an isolated SQLite test database.

### 4.3 Manual Testing

Application pages will be manually reviewed for usuability, navigation, layout, and browser compatibility.

### 4.4 Regression Testing

Automated tests will be executed on pull requests using GitHub Actions

## 5. Functional Test Cases

| ID | Requirement | Test Scenario | Expected Result |
| --- | --- | --- | --- |
| TC-01 | FR-01 | Create a valid ticket | Ticket is saved with a unique ID |
| TC-02 | FR-01 | Create a new ticket | Default status is Open |
| TC-03 | FR-02 | View an existing ticket | Correct details are displayed |
| TC-04 | FR-03 | Edit a ticket | Changes persist in the database |
| TC-05 | FR-04 | Change ticket priority | Updated priority is displayed |
| TC-06 | FR-05 | Change ticket status | Updated status is displayed |
| TC-07 | FR-06 | Add a progress note | Timestamped note is saved |
| TC-08 | FR-06 | Add multiple notes | Previous notes are preserved |
| TC-09 | FR-07 | View dashboard statistics | Counts match database records |
| TC-10 | FR-08 | Filter tickets by status | Only matching tickets appear |
| TC-11 | FR-08 | Reset status filter | All tickets appear |
| TC-12 | FR-09 | Submit empty required fields | Submission is rejected |
| TC-13 | FR-09 | Submit an invalid priority | Submission is rejected |
| TC-14 | FR-09 | Submit an invalid status | Submission is rejected |
| TC-15 | FR-09 | Submit an empty note | Submission is rejected |
| TC-16 | FR-10 | Restart the application | Saved records remain available |

## 6. Non-Functional Test Cases

| ID | Requirement | Test Scenario | Expected Result |
| --- | --- | --- | --- |
| TC-17 | NFR-01 | Load dashboard with 1,000 tickets | Loads within two seconds |
| TC-18 | NFR-02 | Submit a name containing an apostrophe | Name is stored correctly |
| TC-19 | NFR-02 | Submit HTML markup as text | Markup is safely escaped |
| TC-20 | NFR-03 | Insert a note for a nonexistent ticket | Database rejects the operation |
| TC-21 | NFR-04 | Submit an incomplete form | Clear error messages appear |
| TC-22 | NFR-05 | Review Python code | Code follows PEP 8 guidelines |
| TC-23 | NFR-06 | Request a nonexistent ticket | A friendly 404 page appears |
| TC-24 | NFR-07 | Execute automated tests | Development database remains unchanged |
| TC-25 | NFR-08 | Test supported browsers | Core functionality works consistently |

## 7. Automated Testing

Automated tests will be stored in the tests directory.

The pytest framework will be used to execute tests.

Github Actions will automatically run the test suite when pull requests are opened or updated.

## 8. Defect Management

Defects will be documented using GitHub Issues.

Each defect report should include:

- Description
- Steps to reproduce
- Expected behavior
- Actual behavior
- Severity
- Screenshots when applicable

## 9. Exit Criteria

Version 1.0 will be ready for release when:

- All required functional test pass.
- All automated tests pass.
- Non-functional requirements have been verified.
- No unresolved critical or high-severity defects remain.
- Project documentation is complete.
- GitHub Actions checks pass successfully.
