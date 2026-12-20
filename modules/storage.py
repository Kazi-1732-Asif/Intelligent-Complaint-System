
import data
import pickle
import os


# Location of the saved data file
DATA_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "complaint_data.pkl"
)


def save_records():
    """
    Saves all shared project records into a Pickle file.

    Returns:
        str: Success message or error message.
    """

    # Collect all shared records
    records = {
        "complaints": data.complaints,
        "employees": data.employees,
        "pending_complaints": data.pending_complaints,
        "resolved_complaints": data.resolved_complaints,
        "unassigned_complaints": data.unassigned_complaints
    }

    try:
        # Save records using Pickle
        with open(DATA_FILE, "wb") as file:
            pickle.dump(records, file, protocol=pickle.HIGHEST_PROTOCOL)

        return "Records saved successfully."

    except Exception as error:
        return f"Error saving records: {error}"


def load_records():
    """
    Loads saved project records and restores shared collections.

    Returns:
        str: Success message or error message.
    """

    # Check whether the saved file exists
    if not os.path.exists(DATA_FILE):
        return "Error: Saved data file does not exist."

    try:
        # Read saved records
        with open(DATA_FILE, "rb") as file:
            records = pickle.load(file)

        # Check the saved data structure
        if not isinstance(records, dict):
            return "Error: Invalid saved data."

        required_fields = [
            "complaints",
            "employees",
            "pending_complaints",
            "resolved_complaints",
            "unassigned_complaints"
        ]

        for field in required_fields:
            if field not in records:
                return f"Error: Missing saved field: {field}"

        # Validate collection types
        if not isinstance(records["complaints"], list):
            return "Error: Invalid complaints data."

        if not isinstance(records["employees"], list):
            return "Error: Invalid employees data."

        for field in [
            "pending_complaints",
            "resolved_complaints",
            "unassigned_complaints"
        ]:
            if not isinstance(records[field], set):
                return f"Error: Invalid {field} data."

        # Restore existing shared collections
        data.complaints.clear()
        data.complaints.extend(records["complaints"])

        data.employees.clear()
        data.employees.extend(records["employees"])

        data.pending_complaints.clear()
        data.pending_complaints.update(records["pending_complaints"])

        data.resolved_complaints.clear()
        data.resolved_complaints.update(records["resolved_complaints"])

        data.unassigned_complaints.clear()
        data.unassigned_complaints.update(records["unassigned_complaints"])

        return "Records loaded successfully."

    except Exception as error:
        return f"Error loading records: {error}"
