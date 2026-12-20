
import data


def find_available_employee(category):
    """
    Find the most suitable available regular employee for a complaint.

    Supervisors are excluded because they handle escalations.

    Employees are selected based on:
    1. Matching expertise.
    2. Regular employee role.
    3. Availability.
    4. Highest remaining capacity.
    5. Lowest workload when remaining capacity is equal.

    Args:
        category (str): Complaint category.

    Returns:
        dict or None: Selected employee record, or None if
                      no eligible employee is found.
    """

    if not isinstance(category, str) or not category.strip():
        return None

    suitable_employees = []

    for employee in data.employees:
        if (
            category in employee["expertise"]
            and employee["supervisor_id"] is not None
            and employee["available"] is True
            and employee["workload"] < employee["capacity"]
        ):
            suitable_employees.append(employee)

    if not suitable_employees:
        return None

    selected_employee = max(
        suitable_employees,
        key=lambda employee: (
            employee["capacity"] - employee["workload"],
            -employee["workload"]
        )
    )

    return selected_employee


def assign_complaint(complaint_id):
    """
    Automatically assign a pending complaint to the most suitable
    available regular employee and update employee workload.

    Args:
        complaint_id (int): ID of the complaint to assign.

    Returns:
        str: Success message or an appropriate error message.
    """

    if type(complaint_id) != int or complaint_id <= 0:
        return "Invalid complaint ID."

    complaint = None

    for comp in data.complaints:
        if comp["complaint_id"] == complaint_id:
            complaint = comp
            break

    if complaint is None:
        return "Complaint not found."

    if complaint["status"] != "Pending":
        return "Complaint is not pending."

    if complaint["assigned_employee"] is not None:
        return "Complaint is already assigned."

    employee = find_available_employee(complaint["category"])

    if employee is None:
        return "No suitable employee available."

    complaint["assigned_employee"] = employee["employee_id"]
    employee["workload"] += 1

    data.unassigned_complaints.discard(complaint_id)

    return (
        f"Complaint {complaint_id} assigned successfully "
        f"to employee {employee['employee_id']}."
    )
