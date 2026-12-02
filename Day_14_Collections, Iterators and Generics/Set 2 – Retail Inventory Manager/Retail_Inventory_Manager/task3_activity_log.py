
from collections import deque
from datetime import datetime


class InventoryActivityLog:

    def __init__(self):
        self.activities = deque(maxlen=10)

    def add_activity(self, sku: str, action: str,
                     quantity: int) -> None:

        activity = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "sku": sku,
            "action": action,
            "quantity": quantity
        }

        self.activities.append(activity)

        print(f"Activity recorded: {action} - {sku}")

    def display_activities(self) -> None:

        print("\nRecent Stock Movements:")
        print("-" * 60)

        for activity in self.activities:

            print(
                f"{activity['time']} | "
                f"{activity['sku']} | "
                f"{activity['action']} | "
                f"Quantity: {activity['quantity']}"
            )

        print("-" * 60)

    def get_activity_count(self) -> int:
        return len(self.activities)


if __name__ == "__main__":

    log = InventoryActivityLog()

    # Record 12 stock movements
    movements = [
        ("P101", "STOCK ADDED", 20),
        ("P102", "STOCK ADDED", 15),
        ("P103", "STOCK REMOVED", 5),
        ("P104", "STOCK UPDATED", 30),
        ("P105", "STOCK ADDED", 10),
        ("P106", "STOCK REMOVED", 3),
        ("P107", "STOCK ADDED", 25),
        ("P108", "STOCK UPDATED", 40),
        ("P109", "STOCK REMOVED", 2),
        ("P110", "STOCK ADDED", 50),
        ("P111", "STOCK ADDED", 12),
        ("P112", "STOCK REMOVED", 8)
    ]

    for sku, action, quantity in movements:
        log.add_activity(sku, action, quantity)

    log.display_activities()

    print("Total activities stored:", log.get_activity_count())
