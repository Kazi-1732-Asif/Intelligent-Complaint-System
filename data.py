
"""
Shared Data Module
Intelligent Customer Complaint and Escalation System

This module stores the common data collections used by all
other modules of the application.

Main Collections:
    complaints: Stores all registered complaint records.
    employees: Stores all registered employee records.

Complaint Tracking Sets:
    pending_complaints: Stores IDs of pending complaints.
    resolved_complaints: Stores IDs of resolved complaints.
    unassigned_complaints: Stores IDs of complaints awaiting assignment.

Complaint Record Structure:
    {
        "complaint_id": int,
        "customer_id": int,
        "category": str,
        "severity": int,
        "registration_time": datetime,
        "waiting_time": int or float,
        "escalations": int,
        "priority": int,
        "assigned_employee": int or None,
        "status": str,
        "resolution_history": list,
        "escalation_history": list,
        "reopening_history": list
    }

Employee Record Structure:
    {
        "employee_id": int,
        "name": str,
        "expertise": list,
        "capacity": int,
        "workload": int,
        "available": bool,
        "supervisor_id": int or None
    }

All modules should import this module to access shared data.
The collections should not be recreated separately in other modules.
"""

# Main collections
complaints = []
employees = []

# Complaint tracking sets
pending_complaints = set()
resolved_complaints = set()
unassigned_complaints = set()
