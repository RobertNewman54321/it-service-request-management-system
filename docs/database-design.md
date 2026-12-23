# Database Design

## 1. Database Overview

The IT Service Request Management System uses SQLite as its relational database management system.

The database consists of two tables:

-`tickets` - Stores support ticket information.
-`progress_notes` - Stores troubleshooting history.

## 2. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    TICKETS ||--o{ PROGRESS_NOTES: contains

    TICKETS {
        INTEGER id PK
        TEXT title
        TEXT requester_name
        TEXT school
        TEXT room_number
        TEXT description
        TEXT priority
        TEXT status
        TEXT created_at
        TEXT updated_at
    }

    PROGRESS_NOTES {
        INTEGER id PK
        INTEGER ticket_id FK
        TEXT note
        TEXT created_at
    }
```

## 3. Table Definitions

### 3.1 Tickets

Stores individual IT support requests.

| Column | Data Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| title | TEXT | NOT NULL |
| requester_name | TEXT | NOT NULL |
| school | TEXT | NOT NULL |
| room_number | TEXT | NOT NULL |
| description | TEXT | NOT NULL |
| priority | TEXT | NOT NULL, CHECK |
| status | TEXT | NOT NULL, DEFAULT 'Open', CHECK |
| created_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP |
| updated_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP |

### 3.2 Progress Notes

Stores individual troubleshooting updates associated
with support tickets.

| Column | Data Type | Constraints |
| --- | --- | --- |
| id | INTEGER | PRIMARY KEY |
| ticket_id | INTEGER | NOT NULL, FOREIGN KEY |
| note | TEXT | NOT NULL |
| created_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP |

## 4. Table Relationships

The tickets and progress_notes tables have a one-to-many relationship.

- One ticket can contain zero or more progress notes.
- Each progress note belongs to exactly one ticket.
- The progress_notes.ticket_id foreign key references tickets.id

## 5. Data Integrity

### Priority Constraints

The priority column shall accept the following values:

- Low
- Medium
- High
- Critical

### Status Constraints

The status column shall only accept the following values:

- Open
- In Progress
- Resolved
- Closed

### Referential Integrity

- Foreign key enforcement shall be enabled for every SQLite database connection.
- Progress notes must reference an existing ticket.
- Ticket deletion shall be restricted when associated progress progress notes exist.

## 6. Database Design Decisions

### SQLite

SQLite was selected because of its lightweight architecture, minimal configuration requirements, and suitability for a small-scale businesss application prototype.

### Database Normalization

Progress notes are stored in a separate table to prevent unnecessary duplication of ticket information and support multiple troubleshooting updates per ticket.

### Room Number Data Type

Room number are stored as TEXT to accommodate alphanumeric locations such as A101, B391, and LAB-2.

### Parameterized Queries

All SQL operations involving user-provided values shall use parameterized queries to reduce the risk of SQL injection.

## 7. Future Enhancements

- User and technician accounts
- Technician assignment relationships
- School directory table
- Ticket status history
- Database indexes based on measured query performance.
    