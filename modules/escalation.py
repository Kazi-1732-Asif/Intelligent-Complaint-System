
import data
from datetime import datetime


def find_supervisor(employee_id):
    """
    Find the supervisor assigned to a regular employee.

    Args:
        employee_id (int): ID of the regular employee.

    Returns:
        dict or None: Supervisor record if found.
    """

    employee = next(
        (
            emp for emp in data.employees
            if emp["employee_id"] == employee_id
        ),
        None
    )

    if employee is None or employee["supervisor_id"] is None:
        return None

    supervisor_id = employee["supervisor_id"]

    return next(
        (
            emp for emp in data.employees
            if emp["employee_id"] == supervisor_id
            and emp["supervisor_id"] is None
        ),
        None
    )


def format_time_ago(timestamp):
    """
    Convert a datetime value into a readable time-ago format.

    Args:
        timestamp (datetime): Time to compare with the current time.

    Returns:
        str: Readable elapsed time.
    """

    elapsed_seconds = (datetime.now() - timestamp).total_seconds()

    if elapsed_seconds < 60:
        return "Just now"

    minutes = int(elapsed_seconds // 60)

    if minutes < 60:
        return f"{minutes} minutes ago"

    hours = int(minutes // 60)

    if hours < 24:
        return f"{hours} hours ago"

    days = int(hours // 24)

    return f"{days} days ago"


def escalate_complaint(complaint_id):
    """
    Escalate a complaint when its waiting time exceeds the threshold.

    Args:
        complaint_id (int): ID of the complaint.

    Returns:
        dict or str: Escalation details or an error message.
    """

    complaint = next(
        (
            comp for comp in data.complaints
            if comp["complaint_id"] == complaint_id
        ),
        None
    )

    if complaint is None:
        return "Complaint not found."

    if complaint["status"] != "Pending":
        return "Only pending complaints can be escalated."

    if complaint["assigned_employee"] is None:
        return "Complaint must be assigned before escalation."

    if complaint["escalations"] >= 3:
        return "Maximum escalation limit reached."

    severity = complaint["severity"]

    if severity == 1:
        threshold = 12
    elif severity <= 3:
        threshold = 8
    elif severity <= 5:
        threshold = 3
    else:
        threshold = 1

    next_escalation = complaint["escalations"] + 1
    threshold *= next_escalation

    waiting_hours = (
        datetime.now() - complaint["registration_time"]
    ).total_seconds() / 3600

    if waiting_hours < threshold:
        return "Escalation not due yet."

    supervisor = find_supervisor(complaint["assigned_employee"])

    if supervisor is None:
        return "Supervisor not found."

    complaint["escalations"] += 1

    escalation_record = {
        "escalation_number": complaint["escalations"],
        "supervisor_id": supervisor["employee_id"],
        "timestamp": datetime.now()
    }

    complaint["escalation_history"].append(escalation_record)

    result = escalation_record.copy()
    result["time_ago"] = format_time_ago(result["timestamp"])

    return result


def redistribute_complaints(employee_id):
    """
    Redistribute pending complaints from an unavailable employee.

    Supervisors are excluded from receiving regular assignments.

    Args:
        employee_id (int): ID of the unavailable employee.

    Returns:
        list or str: Redistribution results or an error message.
    """

    employee = next(
        (
            emp for emp in data.employees
            if emp["employee_id"] == employee_id
        ),
        None
    )

    if employee is None:
        return "Employee not found."

    employee["available"] = False

    redistributed = []

    for complaint in data.complaints:

        if (
            complaint["assigned_employee"] != employee_id
            or complaint["status"] != "Pending"
        ):
            continue

        suitable_employees = [
            emp for emp in data.employees
            if emp["employee_id"] != employee_id
            and emp["supervisor_id"] is not None
            and emp["available"]
            and complaint["category"] in emp["expertise"]
            and emp["workload"] < emp["capacity"]
        ]

        if not suitable_employees:
            complaint["assigned_employee"] = None
            data.unassigned_complaints.add(
                complaint["complaint_id"]
            )
            continue

        new_employee = max(
            suitable_employees,
            key=lambda emp: (
                emp["capacity"] - emp["workload"],
                -emp["workload"]
            )
        )

        complaint["assigned_employee"] = new_employee["employee_id"]
        new_employee["workload"] += 1

        redistributed.append({
            "complaint_id": complaint["complaint_id"],
            "previous_employee": employee_id,
            "new_employee": new_employee["employee_id"]
        })

    return redistributed


def resolve_complaint(complaint_id, resolution_note):
    """
    Resolve a pending complaint and update employee workload.

    Args:
        complaint_id (int): ID of the complaint.
        resolution_note (str): Description of the resolution.

    Returns:
        str: Result message.
    """

    complaint = next(
        (
            comp for comp in data.complaints
            if comp["complaint_id"] == complaint_id
        ),
        None
    )

    if complaint is None:
        return "Complaint not found."

    if complaint["status"] != "Pending":
        return "Only pending complaints can be resolved."

    employee_id = complaint["assigned_employee"]

    if employee_id is not None:
        employee = next(
            (
                emp for emp in data.employees
                if emp["employee_id"] == employee_id
            ),
            None
        )

        if employee is not None and employee["workload"] > 0:
            employee["workload"] -= 1

    complaint["status"] = "Resolved"
    complaint["assigned_employee"] = None

    data.pending_complaints.discard(complaint_id)
    data.resolved_complaints.add(complaint_id)
    data.unassigned_complaints.discard(complaint_id)

    complaint["resolution_history"].append({
        "resolution_note": resolution_note,
        "timestamp": datetime.now()
    })

    return "Complaint resolved successfully."


def reopen_complaint(complaint_id, reopening_reason):
    """
    Reopen a previously resolved complaint.

    Args:
        complaint_id (int): ID of the complaint.
        reopening_reason (str): Reason for reopening.

    Returns:
        str: Result message.
    """

    complaint = next(
        (
            comp for comp in data.complaints
            if comp["complaint_id"] == complaint_id
        ),
        None
    )

    if complaint is None:
        return "Complaint not found."

    if complaint["status"] != "Resolved":
        return "Only resolved complaints can be reopened."

    complaint["status"] = "Pending"
    complaint["assigned_employee"] = None

    data.resolved_complaints.discard(complaint_id)
    data.pending_complaints.add(complaint_id)
    data.unassigned_complaints.add(complaint_id)

    complaint["reopening_history"].append({
        "reason": reopening_reason,
        "timestamp": datetime.now()
    })

    return "Complaint reopened successfully."
