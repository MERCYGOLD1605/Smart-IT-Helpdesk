tickets = {
    101: {"employee": "Rahul", "status": "Closed"},
    102: {"employee": "Priya", "status": "Closed"},
    103: {"employee": "Amit", "status": "Open"},
    104: {"employee": "Neha", "status": "Closed"},
    105: {"employee": "Rohan", "status": "Closed"},
    106: {"employee": "Anjali", "status": "Closed"},
    107: {"employee": "Arjun", "status": "Closed"},
    108: {"employee": "Meera", "status": "Open"},
    109: {"employee": "Kabir", "status": "Closed"},
    110: {"employee": "Isha", "status": "Closed"},
    111: {"employee": "Dev", "status": "Closed"},
    112: {"employee": "Sara", "status": "Closed"},
    113: {"employee": "Nikhil", "status": "Open"},
    114: {"employee": "Pooja", "status": "Closed"},
    115: {"employee": "Vikram", "status": "Closed"},
    116: {"employee": "Tara", "status": "Open"}
}

print("=== SMART IT HELPDESK ASSISTANT ===")

while True:

    user_input = input(
        "\nEnter Ticket ID (or type exit): "
    )

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    try:
        ticket_id = int(user_input)

        if ticket_id in tickets:
            ticket = tickets[ticket_id]

            print("\nTicket Found")
            print("Employee:", ticket["employee"])
            print("Status:", ticket["status"])

        else:
            print("Ticket not found")

    except ValueError:
        print("Please enter a valid Ticket ID")