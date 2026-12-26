import os
import secrets

from flask import Flask, abort, flash, redirect, render_template, request, url_for

import database

# Create the Flask application.
app = Flask(__name__)

# Use a configured secret key or generate one for local development.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

# Define the priority values accepted by the application.
PRIORITIES = ("Low", "Medium", "High", "Critical")

# Define the permitted ticket lifecycle statuses.
STATUSES = ("Open", "In Progress", "Resolved", "Closed")

# Store the SQLite database inside the Flask's instance directory.
app.config["DATABASE"] = os.path.join(
    app.instance_path, "service_requests.db"
)

# Create the instance directory if it does not already exist.
os.makedirs(app.instance_path, exist_ok=True)

# Register database connection and initialization commands.
database.init_app(app)


@app.route("/")
def dashboard():
    """Display the IT service request dashboard"""

    # Retrieve ticket records from the database.
    tickets = database.get_all_tickets()

    # Pass the records to the dashboard template.
    return render_template("dashboard.html", tickets=tickets)

@app.route("/tickets/new", methods=["GET", "POST"])
def create_ticket():
    """Display the ticket form and process new support requests."""

    error = None

    # Process submitted ticket information.
    if request.method == "POST":

        # Remove leading and trailing whitespace from user input.
        title = request.form.get("title", "").strip()
        requester_name = request.form.get("requester_name", "").strip()
        school = request.form.get("school", "").strip()
        room_number = request.form.get("room_number", "").strip()
        priority = request.form.get("priority", "").strip()
        description = request.form.get("description", "").strip()

        # Ensure all required fields contain meaningful input.
        if not all([title, requester_name, school, room_number, priority, description]):
            error = "All fields are required."

        # Reject priority values outside the approved list.
        elif priority not in PRIORITIES:
            error = "Please select a valid priority."

        else:
            # Save the validated ticket to SQLite.
            database.insert_ticket(
                title, 
                requester_name,
                school,
                room_number,
                priority,
                description
            )

            # Confirm successful creation and return to the dashboard.
            flash("Support ticket created successfully.")
            return redirect(url_for("dashboard"))
    # Display the form or redisplay it after validation fails.
    return render_template(
        "create_ticket.html",
        error=error,
        priorities=PRIORITIES
    )


@app.route("/tickets/<int:ticket_id>")
def ticket_details(ticket_id):
    """ Display the complete details of an individual support ticket."""

    # Retrieve the requested ticket from the database.
    ticket = database.get_ticket_by_id(ticket_id)

    if ticket is None:
        abort(404)

    # Pass the ticket information to the details template.
    return render_template("ticket_details.html", ticket=ticket)


@app.route("/tickets/<int:ticket_id>/edit", methods=["GET", "POST"])
def edit_ticket(ticket_id):
    """ Display the ticket editing form and process submitted changes. """

    # Retrieve the existing ticket from the database.
    ticket = database.get_ticket_by_id(ticket_id)

    # Return a 404 response if the ticket does not exist.
    if ticket is None:
        abort(404)

    error = None

    # Process changes submitted through the editing form.
    if request.method == "POST":

        # Remove leading and trailing whitespace from user input.
        title = request.form.get("title", "").strip()
        requester_name = request.form.get("requester_name").strip()
        school = request.form.get("school", "").strip()
        room_number = request.form.get("room_number", "").strip()
        priority = request.form.get("priority", "").strip()
        status = request.form.get("status", "").strip()
        description = request.form.get("description", "").strip()

        # Ensure all required fields contain meaningful input.
        if not all ([title, requester_name, school, room_number, 
                     priority, status, description]):
            error = "All fields are required."

        # Validate priority against approved values.
        elif priority not in PRIORITIES:
            error = "Please select a valid priority."

        elif status not in STATUSES:
            error = "Please select a valid status."

        else:
            # Save the validated chnages to SQLite.
            database.update_ticket(
                ticket_id,
                title,
                requester_name,
                school,
                room_number,
                priority,
                status,
                description
            )

            # Confirm the update and return to the ticket details.
            flash("Support ticket updated successfully.")

            return redirect(
                url_for("ticket_details", ticket_id=ticket_id)
            )

    # Preserve submitted values if validation fails.
    # Otherwise, populate the form using the existing database record.
    values = request.form if request.method == "POST" else ticket

    return render_template(
        "edit_ticket.html",
        ticket=ticket,
        values=values,
        priorities=PRIORITIES,
        statuses=STATUSES,
        error=error
    )
