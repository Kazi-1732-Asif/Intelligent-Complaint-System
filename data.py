
# ==========================================
# SHARED DATA FILE
# Intelligent Customer Complaint and Escalation System
# ==========================================

from datetime import datetime

# Main collections
complaints = []
employees = []

# Complaint tracking sets
pending_complaints = set()
resolved_complaints = set()
unassigned_complaints = set()


# Sample complaint structure
sample_complaint = {
    "complaint_id": 101,
    "customer_id": 501,
    "category": "Technical",
    "severity": 4,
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


# Sample employee structure
sample_employee = {
    "employee_id": 201,
    "name": "Rahul",
    "expertise": ["Technical"],
    "capacity": 3,
    "workload": 0,
    "available": True,
    "supervisor_id": 301
}
