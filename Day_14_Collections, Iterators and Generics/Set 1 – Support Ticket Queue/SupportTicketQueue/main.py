# Task 1 – Remove duplicate tickets using a set


from dataclasses import dataclass
from datetime import datetime
from operator import attrgetter


@dataclass
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool


def remove_duplicates(tickets):

    seen = set()
    unique_tickets = []

    # Sort tickets by creation time
    sorted_tickets = sorted(
        tickets,
        key=attrgetter("created_at", "ticket_no")
    )

    # Check duplicate tickets
    for ticket in sorted_tickets:

        duplicate_key = (
            ticket.user.casefold(),
            ticket.summary.casefold()
        )

        if duplicate_key not in seen:

            seen.add(duplicate_key)
            unique_tickets.append(ticket)

    return unique_tickets


# Sample test data
tickets = [
    Ticket(101, "Arun", "Login issue", 5,
           datetime(2026, 11, 30, 9, 0), "Technical", False),

    Ticket(102, "Bala", "Payment failed", 4,
           datetime(2026, 11, 30, 9, 5), "Billing", False),

    Ticket(103, "Arun", "Login issue", 2,
           datetime(2026, 11, 30, 9, 20), "Technical", False),

    Ticket(104, "Arun", "Password reset", 3,
           datetime(2026, 11, 30, 9, 30), "Account", False),

    Ticket(105, "Bala", "Payment failed", 3,
           datetime(2026, 11, 30, 9, 40), "Billing", False)
]


# Execute duplicate removal
unique_tickets = remove_duplicates(tickets)


# Display results
print("Tickets after duplicate removal")
print("-" * 50)

for ticket in unique_tickets:
    print(
        f"{ticket.ticket_no} | "
        f"{ticket.user} | "
        f"{ticket.summary}"
    )

print("-" * 50)
print(f"Original tickets : {len(tickets)}")
print(f"Unique tickets   : {len(unique_tickets)}")
print(f"Duplicates removed: {len(tickets) - len(unique_tickets)}")


# Task 2 – Sort tickets using key functions and operator.attrgetter


from dataclasses import dataclass
from datetime import datetime
from operator import attrgetter


@dataclass
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool


def sort_tickets(tickets):

    # First: Ticket number ascending
    result = sorted(
        tickets,
        key=attrgetter("ticket_no")
    )

    # Second: Creation time ascending
    result.sort(
        key=attrgetter("created_at")
    )

    # Third: Priority descending
    result.sort(
        key=lambda ticket: ticket.priority,
        reverse=True
    )

    return result


# Sample test data
tickets = [
    Ticket(101, "Arun", "Login issue", 3,
           datetime(2026, 11, 30, 9, 0), "Technical", False),

    Ticket(102, "Bala", "Payment failed", 5,
           datetime(2026, 11, 30, 9, 10), "Billing", False),

    Ticket(103, "Charan", "Password reset", 4,
           datetime(2026, 11, 30, 9, 30), "Account", True),

    Ticket(104, "Divya", "App not opening", 5,
           datetime(2026, 11, 30, 9, 10), "Technical", False),

    Ticket(105, "Esha", "Refund request", 5,
           datetime(2026, 11, 30, 9, 20), "Billing", False),

    Ticket(106, "Farhan", "File upload error", 3,
           datetime(2026, 11, 30, 9, 15), "Technical", False)
]


# Execute sorting
sorted_tickets = sort_tickets(tickets)


# Display output
print("Tickets sorted by priority, creation time and ticket number")
print("-" * 75)

for ticket in sorted_tickets:
    print(
        f"Ticket: {ticket.ticket_no} | "
        f"Priority: {ticket.priority} | "
        f"Created: {ticket.created_at} | "
        f"User: {ticket.user}"
    )

# Task 3 – Implement a Priority Queue using heapq


from dataclasses import dataclass
from datetime import datetime
import heapq


@dataclass
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool


def build_priority_queue(tickets):

    priority_queue = []

    for ticket in tickets:

        heapq.heappush(
            priority_queue,
            (
                -ticket.priority,
                ticket.created_at,
                ticket.ticket_no,
                ticket
            )
        )

    return priority_queue


def serve_tickets(priority_queue):

    print("Ticket Serving Order")
    print("-" * 60)

    while priority_queue:

        priority, created_at, ticket_no, ticket = heapq.heappop(
            priority_queue
        )

        print(
            f"Ticket: {ticket.ticket_no} | "
            f"User: {ticket.user} | "
            f"Priority: {ticket.priority} | "
            f"Created: {ticket.created_at}"
        )


# Sample test data
tickets = [
    Ticket(101, "Arun", "Login issue", 5,
           datetime(2026, 11, 30, 9, 20), "Technical", False),

    Ticket(102, "Bala", "Payment failed", 3,
           datetime(2026, 11, 30, 9, 10), "Billing", False),

    Ticket(103, "Charan", "Password reset", 5,
           datetime(2026, 11, 30, 9, 10), "Account", False),

    Ticket(104, "Divya", "App not opening", 4,
           datetime(2026, 11, 30, 9, 30), "Technical", False),

    Ticket(105, "Esha", "Refund request", 5,
           datetime(2026, 11, 30, 9, 10), "Billing", False),

    Ticket(106, "Farhan", "File upload error", 2,
           datetime(2026, 11, 30, 9, 15), "Technical", False)
]


# Build the priority queue
priority_queue = build_priority_queue(tickets)


# Serve tickets
serve_tickets(priority_queue)

# Task 4 – Ticket reports using Counter and defaultdict


from dataclasses import dataclass
from datetime import datetime
from collections import Counter, defaultdict


@dataclass
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    resolved: bool


def tickets_per_category(tickets):

    category_count = Counter(
        ticket.category for ticket in tickets
    )

    print("TICKETS PER CATEGORY")
    print("-" * 35)

    for category, count in sorted(category_count.items()):
        print(f"{category:<12}: {count}")

    return category_count


def tickets_per_user(tickets):

    user_tickets = defaultdict(list)

    for ticket in tickets:
        user_tickets[ticket.user].append(ticket.ticket_no)

    print("\nTICKETS PER USER")
    print("-" * 35)

    for user, ticket_numbers in sorted(user_tickets.items()):
        print(f"{user:<12}: {ticket_numbers}")

    return user_tickets


# Sample test data
tickets = [
    Ticket(101, "Arun", "Login issue", 5,
           datetime(2026, 11, 30, 9, 0), "Technical", False),

    Ticket(102, "Bala", "Payment failed", 4,
           datetime(2026, 11, 30, 9, 5), "Billing", False),

    Ticket(103, "Charan", "Password reset", 3,
           datetime(2026, 11, 30, 9, 10), "Account", True),

    Ticket(104, "Arun", "App not opening", 5,
           datetime(2026, 11, 30, 9, 15), "Technical", False),

    Ticket(105, "Bala", "Slow dashboard", 2,
           datetime(2026, 11, 30, 9, 30), "Technical", True),

    Ticket(106, "Esha", "Refund request", 3,
           datetime(2026, 11, 30, 9, 25), "Billing", False),

    Ticket(107, "Charan", "Change email", 2,
           datetime(2026, 11, 30, 9, 40), "Account", False),

    Ticket(108, "Arun", "Website error", 4,
           datetime(2026, 11, 30, 9, 45), "Technical", False),

    Ticket(109, "Esha", "Payment failed", 3,
           datetime(2026, 11, 30, 10, 0), "Billing", False),

    Ticket(110, "Bala", "Order not received", 5,
           datetime(2026, 11, 30, 10, 10), "Delivery", False)
]


# Generate reports
category_report = tickets_per_category(tickets)

user_report = tickets_per_user(tickets)

# Task 5 – Custom Iterator for Unresolved Tickets


from dataclasses import dataclass
from datetime import datetime


@dataclass
class Ticket:
    ticket_no: int
    user: str
    summary: str
    priority: int
    created_at: datetime
    resolved: bool


class UnresolvedTicketIterator:

    def __init__(self, tickets: list[Ticket]) -> None:
        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self) -> Ticket:

        while self.index < len(self.tickets):

            ticket = self.tickets[self.index]
            self.index += 1

            if not ticket.resolved:
                return ticket

        raise StopIteration


# Test data
tickets = [
    Ticket(101, "Arun", "Login issue", 5,
           datetime(2026, 11, 30, 9, 0), False),

    Ticket(102, "Bala", "Payment failed", 4,
           datetime(2026, 11, 30, 9, 10), True),

    Ticket(103, "Charan", "App crashing", 5,
           datetime(2026, 11, 30, 9, 20), False),

    Ticket(104, "Esha", "Password reset", 3,
           datetime(2026, 11, 30, 9, 30), True),

    Ticket(105, "Arun", "Network issue", 4,
           datetime(2026, 11, 30, 9, 40), False)
]


# Create custom iterator
unresolved_iterator = UnresolvedTicketIterator(tickets)

print("Unresolved Tickets:")

for ticket in unresolved_iterator:
    print(
        f"Ticket: {ticket.ticket_no} | "
        f"User: {ticket.user} | "
        f"Summary: {ticket.summary}"
    )
