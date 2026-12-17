
import data
from datetime import datetime


def find_supervisor(employee_id):
    """
    Finds and returns the supervisor of a given employee.

    Args:
        employee_id (int): ID of the employee.

    Returns:
        dict: Supervisor's employee record if found.
        None: If the employee or supervisor does not exist.
    """

    # Find the employee
    employee = None

    for emp in data.employees:
        if emp["employee_id"] == employee_id:
            employee = emp
            break

    if employee is None:
        return None

    # Get supervisor ID
    supervisor_id = employee.get("supervisor_id")

    if supervisor_id is None:
        return None

    # Find the supervisor
    for emp in data.employees:
        if emp["employee_id"] == supervisor_id:
            return emp

    return None


def escalate_complaint(complaint_id):
    """
    Finds a complaint, validates its status, and checks whether
    its severity-based escalation deadline has been reached.

    Args:
        complaint_id (int): ID of the complaint.

    Returns:
        dict: Complaint record if escalation is due.
        str: Message if the complaint cannot be processed yet.
    """

    # Find the complaint
    complaint = None

    for comp in data.complaints:
        if comp["complaint_id"] == complaint_id:
            complaint = comp
            break

    if complaint is None:
        return "Complaint not found."

    # Check whether complaint is pending
    if complaint["status"] != "Pending":
        return "Complaint is not pending."

    # Determine threshold based on severity
    severity = complaint["severity"]

    if severity == 1:
        threshold = 12
    elif 2 <= severity <= 3:
        threshold = 8
    elif 4 <= severity <= 5:
        threshold = 3
    elif severity > 5:
        threshold = 1
    else:
        return "Invalid complaint severity."

    # Calculate elapsed time
    elapsed_time = datetime.now() - complaint["registration_time"]
    elapsed_hours = elapsed_time.total_seconds() / 3600

    # Calculate next escalation deadline
    next_deadline = (complaint.get("escalations", 0) + 1) * threshold

    # Check whether escalation is due
    if elapsed_hours < next_deadline:
        return "Escalation not due yet."

    return complaint
