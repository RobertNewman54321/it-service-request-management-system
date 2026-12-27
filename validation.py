""" Provide shared form processing and validation for support tickets. """

# Define the priority values accepted by the application.
PRIORITIES = ("Low", "Medium", "High", "Critical")

# Define the permitted ticket lifecycle statuses.
STATUSES = ("Open", "In Progress", "Resolved", "Closed")

def get_ticket_form_data(form, editing=False):
    """ Extract and clean ticket information from submitted form data. """

    # Collect the fields shared by the ticket creation and editing.
    ticket_data = {
        "title": form.get("title", "").strip(),
        "requester_name": form.get("requester_name", "").strip(),
        "school": form.get("school", "").strip(),
        "room_number": form.get("room_number", "").strip(),
        "priority": form.get("priority", "").strip(),
        "description": form.get("description", "").strip(),
    }

    # New tickets receive their default status from the database.
    if editing:
        ticket_data["status"] = form.get("status", "").strip()

    return ticket_data


def validate_ticket(ticket_data):
    """ Return the first validation error or None if the ticket is valid. """

    # All fields collected from the form are required.
    if not all(ticket_data.values()):
        return "All fields are required."

    # Reject priority values outside the approved list.
    if ticket_data["priority"] not in PRIORITIES:
        return "Please select a valid priority."

    # Status is collected only when editing an existing ticket.
    if "status" in ticket_data and ticket_data["status"] not in STATUSES:
        return "Please select a valid status."

    return None

def validate_progress_note(note):
    """ Return a validation error if a progress note is empty. """

    # Prevent empty or whitespace-only troubleshooting entries.
    if not note.strip():
        return "Progress note cannot be empty."

    return None