
import data


EMPLOYEE_EXPERTISE = [
    "Technical",
    "Billing",
    "Account",
    "Delivery",
    "General"
]


def add_employee(employee_data):
    """
    Registers a supervisor or regular employee.

    Validates employee information, generates an ID according
    to the employee's role, and updates shared employee records.

    Args:
        employee_data (dict): Contains name, expertise, capacity,
                              role and supervisor ID.

    Returns:
        int or str: Generated employee ID or an error message.
    """

    # Check input type
    if not isinstance(employee_data, dict):
        return "Invalid input: Expected a dictionary."

    # Check required fields
    required_fields = [
        "name", "expertise", "capacity", "role", "supervisor_id"
    ]

    for field in required_fields:
        if field not in employee_data:
            return f"Missing required field: {field}"

    # Validate name
    name = employee_data["name"]

    if not isinstance(name, str) or not name.strip():
        return "Invalid employee name."

    # Validate expertise
    expertise = employee_data["expertise"]

    if not isinstance(expertise, list) or not expertise:
        return "Invalid expertise. Provide a non-empty list."

    for skill in expertise:
        if skill not in EMPLOYEE_EXPERTISE:
            return f"Invalid expertise category: {skill}"

    # Validate capacity
    capacity = employee_data["capacity"]

    if type(capacity) != int or capacity < 1:
        return "Invalid capacity. It must be a positive integer."

    # Validate role
    role = employee_data["role"]

    if role not in ["Employee", "Supervisor"]:
        return "Invalid role. Choose Employee or Supervisor."

    # Validate supervisor ID
    supervisor_id = employee_data["supervisor_id"]

    if role == "Supervisor":
        if supervisor_id is not None:
            return "A supervisor must have supervisor_id as None."

        id_range = range(301, 400)

    else:
        if type(supervisor_id) != int or not 301 <= supervisor_id <= 399:
            return "Invalid supervisor ID."

        supervisor = next(
            (
                employee for employee in data.employees
                if employee["employee_id"] == supervisor_id
            ),
            None
        )

        if supervisor is None:
            return "Supervisor ID does not exist."

        if supervisor["supervisor_id"] is not None:
            return "The provided ID does not belong to a supervisor."

        id_range = range(201, 300)

    # Generate unique ID within the selected range
    existing_ids = {
        employee["employee_id"]
        for employee in data.employees
    }

    employee_id = next(
        (number for number in id_range if number not in existing_ids),
        None
    )

    if employee_id is None:
        return "No available IDs remaining for this role."

    # Create employee record
    employee = {
        "employee_id": employee_id,
        "name": name.strip(),
        "expertise": expertise.copy(),
        "capacity": capacity,
        "workload": 0,
        "available": True,
        "supervisor_id": supervisor_id
    }

    # Add employee to shared records
    data.employees.append(employee)

    return employee_id
