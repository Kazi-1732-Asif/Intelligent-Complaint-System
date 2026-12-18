
import data
from datetime import datetime


def find_supervisor(employee_id):
    """
    Finds and returns the immediate supervisor of an employee.

    Args:
        employee_id (int): ID of the employee.

    Returns:
        dict: Supervisor's employee record if found.
        None: If the employee or supervisor does not exist.
    """

    employee = None

    for emp in data.employees:
        if emp["employee_id"] == employee_id:
            employee = emp
            break

    if employee is None:
        return None

    supervisor_id = employee.get("supervisor_id")

    if supervisor_id is None:
        return None

    for emp in data.employees:
        if emp["employee_id"] == supervisor_id:
            return emp

    return None


def format_time_ago(timestamp):
    """
    Converts a datetime timestamp into readable relative time.

    Args:
        timestamp (datetime): The time to format.

    Returns:
        str: Relative time such as '2 hours ago'.
    """

    elapsed_seconds = int(
        (datetime.now() - timestamp).total_seconds()
    )

    if elapsed_seconds < 60:
        return "Just now"

    elif elapsed_seconds < 3600:
        minutes = elapsed_seconds // 60
        return f"{minutes} minutes ago"

    elif elapsed_seconds < 86400:
        hours = elapsed_seconds // 3600
        return f"{hours} hours ago"

    else:
        days = elapsed_seconds // 86400
        return f"{days} days ago"


def escalate_complaint(complaint_id):
    """
    Checks whether a complaint is eligible for escalation and,
    if eligible, records its escalation to the assigned employee's
    immediate supervisor.

    Args:
        complaint_id (int): ID of the complaint.

    Returns:
        dict: Updated complaint record with readable escalation history.
        str: Message if escalation cannot be performed.
    """

    complaint = None

    for comp in data.complaints:
        if comp["complaint_id"] == complaint_id:
            complaint = comp
            break

    if complaint is None:
        return "Complaint not found."

    if complaint["status"] != "Pending":
        return "Complaint is not pending."

    current_escalations = complaint.get("escalations", 0)

    if current_escalations >= 3:
        return "Maximum escalation limit reached."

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

    elapsed_time = datetime.now() - complaint["registration_time"]
    elapsed_hours = elapsed_time.total_seconds() / 3600

    next_deadline = (current_escalations + 1) * threshold

    if elapsed_hours < next_deadline:
        return "Escalation not due yet."

    employee_id = complaint.get("assigned_employee")

    if employee_id is None:
        return "Complaint has no assigned employee."

    supervisor = find_supervisor(employee_id)

    if supervisor is None:
        return "Supervisor not found."

    history_record = {
        "escalation_number": current_escalations + 1,
        "supervisor_id": supervisor["employee_id"],
        "supervisor_name": supervisor["name"],
        "escalation_time": datetime.now()
    }

    complaint["escalations"] = current_escalations + 1

    complaint.setdefault("escalation_history", []).append(
        history_record
    )

    readable_history = []

    for record in complaint["escalation_history"]:
        readable_record = record.copy()

        readable_record["escalation_time"] = format_time_ago(
            record["escalation_time"]
        )

        readable_history.append(readable_record)

    result = complaint.copy()
    result["escalation_history"] = readable_history

    return result


def redistribute_complaints(employee_id):
    """
    Redistributes pending complaints assigned to an unavailable employee.

    Selects suitable employees based on highest remaining capacity
    and, in case of a tie, lowest workload.

    Args:
        employee_id (int): ID of the unavailable employee.

    Returns:
        dict: Lists of reassigned and unassigned complaint IDs.
        str: Error message if the employee does not exist.
    """

    old_employee = None

    for emp in data.employees:
        if emp["employee_id"] == employee_id:
            old_employee = emp
            break

    if old_employee is None:
        return "Employee not found."

    old_employee["available"] = False

    reassigned = []
    unassigned = []

    for complaint in data.complaints:

        if (complaint.get("assigned_employee") != employee_id
                or complaint.get("status") != "Pending"):
            continue

        suitable_employees = []

        for emp in data.employees:

            if emp["employee_id"] == employee_id:
                continue

            if (emp.get("available")
                    and complaint["category"] in emp.get("expertise", [])
                    and emp["workload"] < emp["capacity"]):

                suitable_employees.append(emp)

        if suitable_employees:

            new_employee = max(
                suitable_employees,
                key=lambda emp: (
                    emp["capacity"] - emp["workload"],
                    -emp["workload"]
                )
            )

            complaint["assigned_employee"] = new_employee["employee_id"]

            new_employee["workload"] += 1
            old_employee["workload"] = max(
                0, old_employee["workload"] - 1
            )

            reassigned.append(complaint["complaint_id"])

            data.unassigned_complaints.discard(
                complaint["complaint_id"]
            )

        else:
            complaint["assigned_employee"] = None

            old_employee["workload"] = max(
                0, old_employee["workload"] - 1
            )

            unassigned.append(complaint["complaint_id"])

            data.unassigned_complaints.add(
                complaint["complaint_id"]
            )

    return {
        "reassigned": reassigned,
        "unassigned": unassigned
    }


def resolve_complaint(complaint_id, resolution_note):
    """
    Resolves a pending complaint and updates its related records.

    Args:
        complaint_id (int): ID of the complaint to resolve.
        resolution_note (str): Description of how the complaint was resolved.

    Returns:
        str: Result message indicating success or failure.
    """

    # Find the complaint
    complaint = None

    for comp in data.complaints:
        if comp["complaint_id"] == complaint_id:
            complaint = comp
            break

    # Check whether complaint exists
    if complaint is None:
        return "Complaint not found."

    # Check whether complaint is pending
    if complaint["status"] != "Pending":
        return "Complaint is not pending."

    # Get assigned employee ID
    employee_id = complaint.get("assigned_employee")

    # Update employee workload if assigned
    if employee_id is not None:

        for emp in data.employees:
            if emp["employee_id"] == employee_id:

                if emp["workload"] > 0:
                    emp["workload"] -= 1

                break

    # Update complaint status
    complaint["status"] = "Resolved"

    # Update complaint collections
    data.pending_complaints.discard(complaint_id)
    data.resolved_complaints.add(complaint_id)
    data.unassigned_complaints.discard(complaint_id)

    # Record resolution history
    complaint["resolution_history"].append({
        "resolution_time": datetime.now(),
        "resolved_by": employee_id,
        "resolution_note": resolution_note
    })

    return "Complaint resolved successfully."


def reopen_complaint(complaint_id, reopening_reason):
    """
    Reopens a resolved complaint and returns it to the unassigned state.

    Args:
        complaint_id (int): ID of the complaint to reopen.
        reopening_reason (str): Reason for reopening the complaint.

    Returns:
        str: Result message indicating success or failure.
    """

    # Find the complaint
    complaint = None

    for comp in data.complaints:
        if comp["complaint_id"] == complaint_id:
            complaint = comp
            break

    # Check whether complaint exists
    if complaint is None:
        return "Complaint not found."

    # Check complaint status
    if complaint["status"] == "Pending":
        return "Complaint is already pending."

    if complaint["status"] != "Resolved":
        return "Complaint cannot be reopened."

    # Store previous employee ID
    previous_employee = complaint.get("assigned_employee")

    # Remove previous assignment
    complaint["assigned_employee"] = None

    # Update complaint status
    complaint["status"] = "Pending"

    # Update complaint collections
    data.resolved_complaints.discard(complaint_id)
    data.pending_complaints.add(complaint_id)
    data.unassigned_complaints.add(complaint_id)

    # Record reopening history
    complaint["reopening_history"].append({
        "reopening_time": datetime.now(),
        "previous_employee": previous_employee,
        "reopening_reason": reopening_reason
    })

    return "Complaint reopened successfully."
