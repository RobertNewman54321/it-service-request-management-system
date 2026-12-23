# User Stories and Acceptance 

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