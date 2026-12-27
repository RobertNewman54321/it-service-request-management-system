import sqlite3

import click
from flask import current_app, g

def get_db():
    """ Return the database connection for the current request."""

    # Reuse the existing connection during the same request.
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])

        # Allow database columns to be accessed by name.
        g.db.row_factory = sqlite3.Row

        # Enforce foreign key relationships on every connection.
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db

def close_db(error=None):
    """Close the database connection when the request ends."""

    # Remove the connection from Flask's application context.
    db = g.pop("db", None)

    if db is not None:
        db.close()

def init_db():
    """Create the database tables using the SQL schema."""

    db = get_db()

    # Read and execute the SQL statements in schema.sql.
    with current_app.open_resource("schema.sql", mode="r") as file:
        db.executescript(file.read())


@click.command("init-db")
def init_db_command():
    """Initialize the database from the command line."""

    init_db()
    click.echo("Database initialized successfully.")


def init_app(app):
    """Register database functionality with the Flask application."""

    # Automatically close database connection after use.
    app.teardown_appcontext(close_db)

    # Register the custom database initialization command.
    app.cli.add_command(init_db_command)

def insert_ticket(title, requester_name, school, room_number, priority, description):
    """ Insert a new support ticket into the database."""

    db = get_db()

    # Commit successful changes or roll back failed transactions.
    with db:
        db.execute(
            """
            INSERT INTO tickets (
                title, 
                requester_name,
                school, 
                room_number,
                priority,
                description
            )
            VALUES (?,?,?,?,?,?)
            """,
            (
                title,
                requester_name,
                school,
                room_number,
                priority,
                description
            )
        )

def get_all_tickets(status=None):
    """ Retrieve all support tickets, displaying the newest first. """

    db = get_db()

    # Select only the columns required by the dashboard.
    query = """
        SELECT id, title, priority, status
        FROM tickets
    """

    parameters = ()

    # Restrict results when a status filter is supplied.
    if status is not None:
        query += " WHERE status = ?"
        parameters = (status,)

    # Display the newest tickets first.
    query += " ORDER BY created_at DESC, id DESC"

    tickets = db.execute(query, parameters).fetchall()

    return tickets

def get_ticket_by_id(ticket_id):
    """ Retrieve an individual support ticket using its unique ID."""

    db = get_db()

    # Use a parameterized query to retrieve the requested ticket.
    ticket = db.execute(
        """
        SELECT id, title, requester_name, school, room_number, 
            description, priority, status, created_at, updated_at
        FROM tickets
        WHERE id = ?
        """,
        (ticket_id, )
    ).fetchone()

    return ticket

def update_ticket(ticket_id, title, requester_name, school,
                   room_number, priority, status, description):

    """ Update an existing support ticket and its modification timestamp. """

    db = get_db()

    # Commit the update or roll back the transaction if it fails.
    with db:
        db.execute(
            """
            UPDATE tickets
            SET title = ?,
                requester_name = ?,
                school = ?,
                room_number = ?,
                priority = ?,
                status = ?,
                description = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?    
            """,
            (
                title, 
                requester_name,
                school,
                room_number,
                priority,
                status,
                description,
                ticket_id
            )
        )


def insert_progress_note(ticket_id, note):
    """ Saving a troubleshooting note for an existing support ticket. """

    db = get_db()

    # Append a new note without modifying previous troubleshooting history.
    with db:
        db.execute(
            """
            INSERT INTO progress_notes (ticket_id, note)
            VALUES (?, ?)
            """,
            (ticket_id, note),
        )


def get_progress_notes(ticket_id):
    """ Retrieve a ticket's progress notes in chronological order. """

    db = get_db()

    # Use the note ID to resolve identical timestamps consistently.
    notes = db.execute(
        """
        SELECT id, ticket_id, note, created_at
        FROM progress_notes
        WHERE ticket_id = ?
        ORDER BY created_at ASC, id ASC
        """,
        (ticket_id,),
    ).fetchall()

    return notes

def get_ticket_statistics():
    """ Retrieve total ticket counts and counts by status. """

    db = get_db()

    # Calculate all dashboard statistics in a single query.
    statistics = db.execute(
        """
        SELECT
            COUNT(*) AS total,
            COUNT(CASE WHEN status = 'Open' THEN 1 END) AS open_count,
            COUNT(CASE WHEN status = 'In Progress' THEN 1 END) AS in_progress_count,
            COUNT(CASE WHEN status = 'Resolved' THEN 1 END) AS resolved_count,
            COUNT(CASE WHEN status = 'Closed' THEN 1 END) AS closed_count
        FROM tickets
        """
    ).fetchone()

    return statistics