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

def get_all_tickets():
    """ Retrieve all support tickets, displaying the newest first. """

    db = get_db()

    # Retrieve only the columns required by the dashboard.
    tickets = db.execute(
        """
        SELECT id, title, priority, status
        FROM tickets
        ORDER BY created_at DESC, id DESC
        """
    ).fetchall()

    return tickets