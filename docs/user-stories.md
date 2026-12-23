# User Stories and Acceptance Criteria

## US-01 - Create a Support Ticket

**Related Requirements:** FR-01, FR-04, FR-09, FR-10

### User Story

As an IT Technician, 
I want to create a support ticket on behalf of a staff member, so that I can document and track their technical issue.

### Acceptance Criteria

- [ ] A technician can access the ticket creation form.
- [ ] The form contains fields for title, requester name, school, room number, description, and priority.
- [ ] All required fields are validated before submission.
- [ ] Empty or whitespace-only required fields are rejected.
- [ ] The system assigns a unique ticket ID.
- [ ] The default ticket status is Open.
- [ ] The system automatically records the creation timestamp.
- [ ] The ticket is saved to the database.
- [ ] The newly created ticket appears on the dashboard.
- [ ] A confirmation message is displayed after successful creation.

### Example Scenario

A teacher at Pinewood Elementary School reports that the classroom projector is not displaying an image.

The IT technician creates a ticket with the following details:

| Field       | Value                                       |
| ----------- | ------------------------------------------- |
| Title       | Projector not displaying                    |
| Requester   | Sarah Johnson                               |
| School      | Pinewood Elementary School                  |
| Room        | 204                                         |
| Description | Projector powers on but displays no signal. |
| Priority    | Medium                                      |

The system saves the ticket, assigns a unique ID,
and sets its status to Open.


## US-02 - View Support Tickets

**Related Requirements:** FR-02, FR-10

### User Story

As an IT technician,
I want to view all support tickets, so that I can identify outstanding technicial issues.

### Acceptance Criteria

- [ ] The dashboard displays a list of support tickets.
- [ ] Each ticket displays its ID, title, priority, and status.
- [ ] Users can select a ticket to view its full details.
- [ ] The system displays a message when no tickets exist.

## US-03 - Edit Support Tickets

**Related Requirements:** FR-03, FR-09, FR-10

### User Story

As an IT technician, 
I want to edit edit existing support tickets, so that I can maintain accurate information.

### Acceptance Criteria

- [ ] Existing ticket information populates the edit form.
- [ ] Technicians can modify ticket information.
- [ ] Updated information is validated before saving.
- [ ] Changes are saved to the database.
- [ ] The last updated timestamp is refreshed.
- [ ] The original ticket ID remains unchanged.

## US-04 - Assign Ticket Priority

**Related Requirements:** FR-04, FR-09

### User Story

As an IT technician, 
I want to assign priorities to support tickets, so that I can address urgent issues first.

### Acceptance Criteria

- [ ] Available priorities are Low, Medium, High, and Critical.
- [ ] A priority can be assigned during ticket creation.
- [ ] A priority can be changed after ticket creation.
- [ ] Invalid priority values are rejected.
- [ ] Updated priorities are displayed on the dashboard.

## US-05 - Update Ticket Status

**Related Requirements:** FR-05, FR-09

### User Story

As an IT technician,
I want to update ticket statuses, so that I can track the progress of support requests.

### Acceptance Criteria

- [ ] Available statuses are Open, In Progress, Resolved, and Closed.
- [ ] New tickets default to Open.
- [ ] Technicians can update the status of existing tickets.
- [ ] Invalid status values are rejected.
- [ ] Status changes are saved to the database.
- [ ] Dashboard counts, reflect status changes.

## US-06 - Add Progress Notes

**Related Requirements:** FR-06, FR-09, FR-10

### User Story

As an IT technician, 
I want to add progress notes to a support ticket, so that I can maintain a history of troubleshooting activities.

### Acceptance Criteria

- [ ] Technicians can add notes to existing tickets.
- [ ] Each note is associated with the correct ticket.
- [ ] Each note receives an automatic timestamp.
- [ ] Empty or whitespace-only notes are rejected.
- [ ] Previous notes are preserved.
- [ ] Notes are displayed in chronological order.


## US-07 - View Dashboard Statistics

**Related Requirements:** FR-07

### User Story

As an IT admin, 
I want to view ticket summary statistics, so that I can monitor the department's workload.

### Acceptance Criteria

- [ ] The dashboard displays the total number of tickets.
- [ ] The dashboard displays counts for each ticket status.
- [ ] Counts reflect current database records.
- [ ] Statuses with no ticket display a count of zero.
- [ ] The sum of all status counts equal the total ticket count.

## US-08 - Filter Support Tickets

**Related Requirements:** FR-08

### User Story

As an IT technician, 
I want to filter tickets by status, so that I can focus on requests that require attention.

### Acceptance Criteria

- [ ] Users can select a status filter
- [ ] Only tickets matching the selected status are displayed.
- [ ] Users can clear the filter to display all tickets.
- [ ] A message is displayed when no tickets match the filter.
- [ ] The currently selected filter is clearly indicated.