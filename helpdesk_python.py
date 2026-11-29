tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]

print("Total Tickets:", len(tickets))

print("\nAll Ticket IDs")

for ticket in tickets:
    print(ticket["ticket_id"])


total_tickets = len(tickets)

print("\nTotal Tickets:")
print(total_tickets)

open_tickets = 0

for ticket in tickets:
    if ticket["status"] == "Open":
        open_tickets += 1

print("\nOpen Tickets:", open_tickets)

closed_tickets = 0

for ticket in tickets:
    if ticket["status"] == "Closed":
        closed_tickets += 1

print("Closed Tickets:", closed_tickets)

print("\nCritical Priority Tickets")

for ticket in tickets:
    if ticket["priority"] == "Critical":
        print(ticket["ticket_id"], ticket["employee"])


print("\nHardware Tickets")

for ticket in tickets:
    if ticket["category"] == "Hardware":
        print(ticket["ticket_id"], ticket["employee"])

total_hours = 0
count = 0

for ticket in tickets:
    if ticket["resolution_hours"] is not None:
        total_hours += ticket["resolution_hours"]
        count += 1

average = total_hours / count

print("\nAverage Resolution Time:", round(average, 2))

print("\nSLA Breached Tickets")

for ticket in tickets:
    if (
        ticket["resolution_hours"] is not None
        and ticket["resolution_hours"] > ticket["sla_hours"]
    ):
        print(ticket["ticket_id"])


department_count = {}

for ticket in tickets:
    dept = ticket["department"]

    if dept in department_count:
        department_count[dept] += 1
    else:
        department_count[dept] = 1

print("\nDepartment Wise Tickets")

for dept, count in department_count.items():
    print(dept, count)


highest_ticket = None
max_hours = -1

for ticket in tickets:
    hours = ticket["resolution_hours"]

    if hours is not None and hours > max_hours:
        max_hours = hours
        highest_ticket = ticket

print("\nHighest Resolution Ticket")
print(highest_ticket)

closed = 0
within_sla = 0

for ticket in tickets:

    if ticket["status"] == "Closed":
        closed += 1

        if ticket["resolution_hours"] <= ticket["sla_hours"]:
            within_sla += 1

sla_percentage = (within_sla / closed) * 100

print("\nSLA Compliance")
print(round(sla_percentage, 2), "%")

print("\n" + "="*40)
print("SMART IT HELPDESK SUMMARY REPORT")
print("="*40)

print("Total Tickets:", len(tickets))
print("Open Tickets:", open_tickets)
print("Closed Tickets:", closed_tickets)
print("Average Resolution Time:", round(average,2))
print("SLA Compliance:", round(sla_percentage,2), "%")