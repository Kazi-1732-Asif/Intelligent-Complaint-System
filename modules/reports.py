
import data
from datetime import datetime


def employee_workload_report(employee_records):
    """
    Generate a workload report for all employees.

    Args:
        employee_records (list): List of employee dictionaries.

    Returns:
        list or str: Employee workload summaries or an error message.
    """

    if not isinstance(employee_records, list):
        return "Invalid input: Expected a list."

    report = []

    for employee in employee_records:

        remaining_capacity = (
            employee["capacity"] - employee["workload"]
        )

        employee_report = {
            "employee_id": employee["employee_id"],
            "name": employee["name"],
            "workload": employee["workload"],
            "capacity": employee["capacity"],
            "remaining_capacity": remaining_capacity,
            "available": employee["available"]
        }

        report.append(employee_report)

    return report


def average_resolution_time(complaint_records):
    """
    Calculate the average resolution time of resolved complaints.

    Uses the latest resolution timestamp for each complaint.

    Args:
        complaint_records (list): List of complaint dictionaries.

    Returns:
        float or str: Average resolution time in hours, rounded
                      to 2 decimal places, or an error message.
    """

    if not isinstance(complaint_records, list):
        return "Invalid input: Expected a list."

    total_hours = 0
    resolved_count = 0

    for complaint in complaint_records:

        if complaint.get("status") != "Resolved":
            continue

        history = complaint.get("resolution_history", [])

        if not history:
            continue

        registration_time = complaint.get("registration_time")

        if not isinstance(registration_time, datetime):
            continue

        resolution_time = history[-1].get("resolution_time")

        if not isinstance(resolution_time, datetime):
            continue

        duration = resolution_time - registration_time

        if duration.total_seconds() < 0:
            continue

        total_hours += duration.total_seconds() / 3600
        resolved_count += 1

    if resolved_count == 0:
        return 0

    average = total_hours / resolved_count

    return round(average, 2)


def priority_wise_pending_report(complaint_records):
    """
    Group pending complaints according to their priority scores.

    Higher-priority groups appear first.

    Args:
        complaint_records (list): List of complaint dictionaries.

    Returns:
        dict or str: Priority scores mapped to complaint IDs,
                     ordered from highest to lowest priority.
    """

    if not isinstance(complaint_records, list):
        return "Invalid input: Expected a list."

    report = {}

    for complaint in complaint_records:

        if complaint.get("status") != "Pending":
            continue

        priority = complaint.get("priority", 0)

        if (
            not isinstance(priority, (int, float))
            or isinstance(priority, bool)
        ):
            continue

        complaint_id = complaint.get("complaint_id")

        if complaint_id is None:
            continue

        if priority not in report:
            report[priority] = []

        report[priority].append(complaint_id)

    report = dict(
        sorted(
            report.items(),
            key=lambda item: item[0],
            reverse=True
        )
    )

    return report
