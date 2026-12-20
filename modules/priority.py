import data
from datetime import datetime


def calculate_priority(complaint):
    """
    Calculate the positive integer priority score of a complaint.

    Priority = 5 * Severity + 2 * Waiting Time + 3 * Escalations

    Waiting time is calculated dynamically in hours.
    The final priority score is rounded to the nearest integer.
    """

    severity = complaint["severity"]
    escalations = complaint["escalations"]
    registration_time = complaint["registration_time"]

    waiting_time = (
        datetime.now() - registration_time
    ).total_seconds() / 3600

    priority_score = (
        5 * severity
        + 2 * waiting_time
        + 3 * escalations
    )

    return max(1, round(priority_score))


def sort_complaints(complaint_records):
    """
    Calculate and update complaint priorities, then sort complaints.

    Higher priority complaints appear first.
    Older complaints appear first when priorities are equal.

    Returns a new sorted list without changing the original list order.
    """

    for complaint in complaint_records:
        complaint["priority"] = calculate_priority(complaint)

    sorted_records = sorted(
        complaint_records,
        key=lambda complaint: (
            -complaint["priority"],
            complaint["registration_time"]
        )
    )

    return sorted_records
