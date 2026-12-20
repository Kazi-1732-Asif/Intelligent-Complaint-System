
import data
from datetime import datetime

# Allowed complaint categories
COMPLAINT_CATEGORIES = [
    "Technical",
    "Billing",
    "Account",
    "Delivery",
    "General"
]


def register_complaint(complaint_data):
    """
    Registers a new customer complaint.

    Validates complaint information, generates a unique ID,
    creates a complaint record and updates shared collections.

    Args:
        complaint_data (dict): Contains customer ID, category
                               and severity.

    Returns:
        int or str: Generated complaint ID or an error message.
    """

    # Check whether input is a dictionary
    if not isinstance(complaint_data, dict):
        return "Invalid input: Expected a dictionary."

    # Check required fields
    required_fields = ["customer_id", "category", "severity"]

    for field in required_fields:
        if field not in complaint_data:
            return f"Missing required field: {field}"

    # Validate customer ID
    customer_id = complaint_data["customer_id"]

    if type(customer_id) != int or customer_id <= 0:
        return "Invalid customer ID."

    # Validate category
    category = complaint_data["category"]

    if category not in COMPLAINT_CATEGORIES:
        return "Invalid complaint category."

    # Validate severity
    severity = complaint_data["severity"]

    if type(severity) != int or severity < 1:
        return "Invalid severity. It must be an integer of at least 1."

    # Generate unique complaint ID
    existing_ids = [
        complaint["complaint_id"]
        for complaint in data.complaints
    ]

    complaint_id = max(existing_ids, default=100) + 1

    # Create complaint record
    complaint = {
        "complaint_id": complaint_id,
        "customer_id": customer_id,
        "category": category,
        "severity": severity,
        "registration_time": datetime.now(),
        "waiting_time": 0,
        "escalations": 0,
        "priority": 0,
        "assigned_employee": None,
        "status": "Pending",
        "resolution_history": [],
        "escalation_history": [],
        "reopening_history": []
    }

    # Add complaint to shared records
    data.complaints.append(complaint)

    # Update complaint tracking sets
    data.pending_complaints.add(complaint_id)
    data.unassigned_complaints.add(complaint_id)

    return complaint_id
