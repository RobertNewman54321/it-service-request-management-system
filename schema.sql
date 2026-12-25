-- Store IT support tickets submitted by technicians.
CREATE TABLE IF NOT EXISTS tickets (

    -- Automatically generate a unique identifier for each ticket.
    id INTEGER PRIMARY KEY,

    -- Store the reported issue and requester information.
    title TEXT NOT NULL,
    requester_name TEXT NOT NULL,
    school TEXT NOT NULL,

    -- Use TEXT to support alphanumeric locations such as A101....
    room_number TEXT NOT NULL,
    description TEXT NOT NULL,
    priority TEXT NOT NULL
        CHECK (priority IN ('Low', 'Medium', 'High', 'Critical')),

    -- New tickets start as Open and must use a valid status.
    status TEXT NOT NULL DEFAULT 'Open'
        CHECK (status IN ('Open', 'In Progress', 'Resolved', 'Closed')),

    -- Record when the ticket was created.
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    -- Application Logic will refresh this timestamp when a ticket is edited.
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);


-- Store troubleshooting notes separately to preserve ticket history
-- and allow multiple progress notes per ticket.
CREATE TABLE IF NOT EXISTS progress_notes (

    -- Automatically generate a unique identifier for each note.
    id INTEGER PRIMARY KEY,

    -- Identify the ticket associated with this progress note.
    ticket_id INTEGER NOT NULL,

    -- Store the technician's troubleshooting update.
    note TEXT NOT NULL,

    -- Automatically record when the note was added.
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

    -- Require an existing ticket and prevent deletion of tickets
    -- that have an associated progress notes.
    FOREIGN KEY (ticket_id)
        REFERENCES tickets(id)
        ON DELETE RESTRICT
);