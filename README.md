# Intelligent Complaint Management System

A Python-based customer complaint management and escalation system designed to automate complaint registration, employee allocation, priority calculation, escalation, resolution, and reporting.

## 1. Project Overview

The Intelligent Complaint Management System is developed to simplify and organize the process of handling customer complaints.

The system allows complaints to be registered, assigned to suitable employees based on their expertise and availability, monitored according to priority, and escalated when necessary.

It also provides employee workload management, complaint resolution tracking, and report generation.

## 2. Key Features

- **Complaint Management:** Register, view, and search customer complaints.
- **Employee Management:** Add employees and supervisors with specific expertise and workload capacity.
- **Automatic Complaint Allocation:** Assign complaints to suitable available employees based on expertise and remaining capacity.
- **Priority Calculation:** Calculate complaint priority using severity, waiting time, and escalation count.
- **Escalation Management:** Escalate complaints when they exceed their specified waiting-time threshold.
- **Complaint Redistribution:** Redistribute pending complaints when an employee becomes unavailable.
- **Resolution Management:** Resolve and reopen complaints while maintaining their history.
- **Report Generation:** Generate employee workload, average resolution time, and priority-wise pending complaint reports.
- **Data Persistence:** Save and restore application records using Python's Pickle module.

## 3. Project Structure

```text
Intelligent-Complaint-System/
│
├── modules/
│   ├── __init__.py
│   ├── allocation.py
│   ├── complaints.py
│   ├── employees.py
│   ├── escalation.py
│   ├── priority.py
│   ├── reports.py
│   └── storage.py
│
├── data.py
├── 04_Main_Integration.ipyn
