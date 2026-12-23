# Application Wireframes

## 1. Dashboard

**Route:** `/`

**Related User Stories:** US-02, US-07, US-08

### Purpose

Provide a centralized interface for monitoring, filtering, and accessing IT support tickets.

### Layout

```text
+-----------------------------------------------------------------------+
| Pinewood Parish School District                    IT Service Desk    |
+-----------------------------------------------------------------------+
| Dashboard                                      [+ Create Ticket]      |
+-----------------------------------------------------------------------+

+------------+------------+---------------+------------+----------------+
| Total      | Open       | In Progress   | Resolved   | Closed         |
|     25     |     8      |       5       |     7      |      5         |
+------------+------------+---------------+------------+----------------+

  Filter by Status: [ All Statuses v ]  [ Apply ]  [ Reset ]

+----+-----------------------+-----------+-------------+----------------+
| ID | Title                 | Priority  | Status      | Action         |
+----+-----------------------+-----------+-------------+----------------+
| 01 | Projector issue       | Medium    | Open        | [View]         |
| 02 | Network outage        | Critical  | In Progress | [View]         |
| 03 | Password reset        | High      | Resolved    | [View]         |
| 04 | Printer offline       | Low       | Closed      | [View]         |
+----+-----------------------+-----------+-------------+----------------+
```

### Functional Behavior

- Create Ticket opens the ticket creation form.
- Summary cards display current database statistics.
- The status dropdown allows users to filter tikcets.
- Apply displays tickets matching the selected status.
- Reset restores the complete ticket list.
- View opens the selected ticket's details.
- Summary counts remain unaffected by status filters.

### Empty State

When no tickets exist, display:

"No Support tickets have been created yet."

When no tickets match a selected filter, display:

"No tickets match the selected status."


## 2. Create Ticket

**Route:** `/tickets/new`

**Related User Stories:** US-01, US-04

### Purpose

Allow IT technicians to create support tickets on behalf of teachers and staff.

### Layout

```text
+-----------------------------------------------------------------------+
| Pinewood Parish School District                    IT Service Desk     |
+-----------------------------------------------------------------------+
| Create Ticket                                    [Back to Dashboard]  |
+-----------------------------------------------------------------------+

  Ticket Title *
  [________________________________________________________]

  Requester Name *
  [________________________________________________________]

  School *
  [________________________________________________________]

  Room Number *
  [________________________________________________________]

  Priority *
  [ Select Priority v ]

  Description *
  +--------------------------------------------------------+
  |                                                        |
  |                                                        |
  |                                                        |
  +--------------------------------------------------------+

  [ Create Ticket ]    [ Cancel ]

  * Required fields
```

### Functional Behavior

- All required fields must be completed.
- Priority options include Low, Medium, High, and Critical.
- New tickets automatically receive an Open status.
- Invalid submissions display descriptive error messages.
- Successful submissions redirect to the dashboard.
- A confirmation messsage appears after successful creation.
- Cancel returns to the dashboard without saving.

## 3. Ticket Details

**Route:** `tickets/<int:ticket_id>`

**Related User Stories:** US-02, US-06

### Purpose

Display individual ticket information and maintain a chronological history of troubleshooting activities.

### Layout

```text
+-----------------------------------------------------------------------+
| Pinewood Parish School District                    IT Service Desk     |
+-----------------------------------------------------------------------+
| Ticket #01                         [Edit Ticket] [Back to Dashboard]   |
+-----------------------------------------------------------------------+

  Title:          Projector issue
  Requester:      Sarah Johnson
  School:         Pinewood Elementary School
  Room:           204
  Priority:       Medium
  Status:         Open
  Created:        2026-01-15 09:30
  Last Updated:   2026-01-15 09:30

  Description
  +--------------------------------------------------------+
  | Projector powers on but displays no signal.             |
  +--------------------------------------------------------+

  Progress Notes
  +--------------------------------------------------------+
  | 2026-01-15 10:00                                       |
  | Inspected classroom projector.                          |
  +--------------------------------------------------------+
  | 2026-01-15 10:30                                       |
  | Identified damaged HDMI cable.                          |
  +--------------------------------------------------------+

  Add Progress Note
  +--------------------------------------------------------+
  |                                                        |
  |                                                        |
  +--------------------------------------------------------+

  [ Add Note ]
```

### Functional Behavior

- Display all information associated with the selected ticket.
- Edit Ticket opens the ticket editing form.
- Progress notes appear in chronological order.
- Each progress note displays its creation timestamp.
- Empty progress notes are rejected.
- Adding a note preserves all previous notes.
- Back to Dashboard returns to the ticket dashboard.

## 4. Edit Ticket

**Route:** `/tickets/<int:ticket_id>/edit`

**Related User Stories:** US-03, US-04, US-05

### Purpose

Allow IT technicians to modify existing ticket information, priority levels, and statuses.

### Layout

```text
+-----------------------------------------------------------------------+
| Pinewood Parish School District                    IT Service Desk     |
+-----------------------------------------------------------------------+
| Edit Ticket #01                                   [Back to Ticket]    |
+-----------------------------------------------------------------------+

  Ticket Title *
  [ Projector issue                                        ]

  Requester Name *
  [ Sarah Johnson                                          ]

  School *
  [ Pinewood Elementary School                             ]

  Room Number *
  [ 204                                                    ]

  Priority *
  [ Medium v ]

  Status *
  [ Open v ]

  Description *
  +--------------------------------------------------------+
  | Projector powers on but displays no signal.             |
  |                                                        |
  +--------------------------------------------------------+

  [ Save Changes ]    [ Cancel ]

  * Required fields
```

### Functional Behavior

- Existing ticket information populates the form.
- Technicians can modify editable ticket fields.
- Priority and status values are validated.
- Ticket IDs and creation timestamps cannot be modified.
- Successful updates refresh the last updated timestamp.
- Save Changes redirects to the ticket details page.
- Cancel returns to the ticket details page without saving.

