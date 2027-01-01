import os
import secrets

from flask import(
     Flask, 
     abort, 
     flash, 
     redirect, 
     render_template, 
     request, 
     url_for,
)
import database
from validation import (
    PRIORITIES,
    STATUSES,
    get_ticket_form_data,
    validate_progress_note,
    validate_ticket,
)

# Create the Flask application.
app = Flask(__name__)

# Use a configured secret key or generate one for local development.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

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

    # Retrieve the selected status from the URL query parameters.
    selected_status = request.args.get("status", "").strip()

    # Ignore unsupported status values and display all tickets.
    if selected_status not in STATUSES:
        selected_status = None

    # Retrieve summary statistics for all support tickets.
    statistics = database.get_ticket_statistics()

    # Retrieve ticket records from the database.
    tickets = database.get_all_tickets(status=selected_status)

    # Pass the records to the dashboard template.
    return render_template(
        "dashboard.html",
        statistics=statistics, 
        tickets=tickets,
        statuses=STATUSES,
        selected_status=selected_status,
    )

@app.route("/tickets/new", methods=["GET", "POST"])
def create_ticket():
    """Display the ticket form and process new support requests."""

    error = None

    # Process submitted ticket information.
    if request.method == "POST":
        # Extract and validate the submitted ticket information.
        ticket_data = get_ticket_form_data(request.form)
        error = validate_ticket(ticket_data)

        if error is None:
            # Save the validated ticket to SQLite.
            database.insert_ticket(**ticket_data)

            flash("Support ticket created successfully.")
            return redirect(url_for("dashboard"))

    # Start with an empty form or preserve submitted values
    # when server-side validation fails.
    values = request.form if request.method == "POST" else {}
    
    # Display the form or redisplay it after validation fails.
    return render_template(
        "create_ticket.html",
        values=values,
        error=error,
        priorities=PRIORITIES,
    )


@app.route("/tickets/<int:ticket_id>")
def ticket_details(ticket_id):
    """ Display the complete details of an individual support ticket."""

    # Retrieve the requested ticket from the database.
    ticket = database.get_ticket_by_id(ticket_id)

    if ticket is None:
        abort(404)

    # Retrieve all progress notes associated with this ticket.
    notes = database.get_progress_notes(ticket_id)

    # Pass the ticket information to the details template.
    return render_template(
        "ticket_details.html", 
        ticket=ticket,
        notes=notes,
        error=None,
    )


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
        # Include the status field when processing an existing ticket.
        ticket_data = get_ticket_form_data(request.form, editing=True)
        error = validate_ticket(ticket_data)

        if error is None:
            # Save the validated changes to SQLite.
            database.update_ticket(ticket_id, **ticket_data)

            # Confirm the update and return to the ticket details.
            flash("Support ticket updated successfully.")
            return redirect(
                url_for("ticket_details", ticket_id=ticket_id)
            )
    # Preserve submitted values after validation errors.
    # Convert the database row to a dictionary for consistent
    # field access in the shared ticket form.
    values = request.form if request.method == "POST" else dict(ticket)

    return render_template(
        "edit_ticket.html",
        ticket=ticket,
        values=values,
        priorities=PRIORITIES,
        statuses=STATUSES,
        error=error,
    )


@app.route("/tickets/<int:ticket_id>/notes", methods=["POST"])
def add_progress_note(ticket_id):
    """ Validate and save a progress note for an existing ticket. """

    # Confirm the ticket exists before accepting a progress note.
    ticket = database.get_ticket_by_id(ticket_id)

    if ticket is None:
        abort(404)

    # Extract and clean the submitted troubleshooting information.
    note = request.form.get("note", "").strip()
    error = validate_progress_note(note)

    if error is not None:
        # Preserve the existing troubleshooting history after an error.
        notes = database.get_progress_notes(ticket_id)

        return render_template(
            "ticket_details.html",
            ticket=ticket,
            notes=notes,
            error=error,
        )

    # Append the validated note to the ticket's history.
    database.insert_progress_note(ticket_id, note)

    flash("Progress note added successfully.")

    return redirect(url_for("ticket_details", ticket_id=ticket_id))