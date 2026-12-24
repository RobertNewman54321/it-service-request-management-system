# Software Requirements

## 1. Functional Requirements

### FR-01 - Create Tickets

The system shall allow IT technicians to create support tickets containing the following information:

- Title
- Requester name
- School
- Room number
- Description
- Priority

The system shall automatically generate a unique ticket ID, creation timestamp, and default status of Open.

### FR-02 - View Tickets

The system shall allow users to view a list of all support tickets and access individual ticket details.

### FR-03 - Edit Tickets

The system shall allow IT technicians to modify existing ticket information and automatically update the last modified timestamp.

### FR-04 - Assign Priority

The system shall allow IT technicians to assign and
modify the priority of support tickets.

The following priority levels shall be supported:

- Low
- Medium
- High
- Critical

### FR-05 - Update Status

The system shall support the following ticket statuses.

- Open 
- In Progress
- Resolved
- Closed

### FR-06 - Progress Notes

The system shall allow IT technicians to add timestamped progress notes to existing tickets while preserving previous notes.

### FR-07 - Dashboard

The system shall display summary counts for:

- Total tickets
- Open tickets
- In Progress tickets
- Resolved tickets 
- Closed tickets

### FR-08 - Filter Tickets

The system shall allow users to filter tickets by status and return to an unfiltered view.

### FR-09 - Input Validation

The system shall validate user input before saving data.

- Required fields must not be empty.
- Priority values must be valid.
- Status values must be valid.
- Progress notes must not be empty.
- Invalid submissions must display descriptive error messages.

### FR-10 - Data Persistence

The system shall store ticket records, and progress notes in a SQLite database.

Records shall remain available after the application is restarted.


## 2. Non-Functional Requirements

### NFR-01 - Performance

The dashboard shall load within two seconds under normal local development conditions with up to 1,000 tickets.

### NFR-02 - Security

- All SQL queries containing user-provided values shall use parameterized queries.
- All user input shall be validated on the server.
- User-provided content shall be escaped whe rendered in HTML templates.

### NFR-03 - Data Integrity

- Each ticket shall have a unique identifier.
- Each progress note shall reference an existing ticket.
- Database constraints shall prevent invalid priority and staus values.
- Failed database transactions shall be rolled back.

### NFR-04 - Usability

- Navigation shall remain consistent across pages.
- Required form fields shall be clearly identified.
- Validation errors shall provide actionable feedback.
- Ticket statuses and priorities shall be clearly displaed.

### NFR-05 - Maintainability

- Python code shall follow PEP 8 style guidelines.
- Application logic, database operations, and HTML templates shall be logically separated.
- Functions shall have descriptive names.
- Complex logic shall be documented where necessary.

### NFR-06 - Reliability

- The application shall handle invalid ticket IDs gracefully.
- Unexpected application errors shall be logged.
- Database records shall perist between application restarts.

### NFR-07 - Testability

- Automated tests shall be written using pytest
- Tests shall use an isolates test database.
- GitHub Actions shall automatically execute tests on pull requests.
'
### NFR-08 - Compatibility
- The application shall support current versions of Google Chrome, Microsoft Edge, and Mozilla Firefox.
- The application shall support Python 3.14.
