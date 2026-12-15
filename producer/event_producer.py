
import csv
import random
import time
import uuid
import os
from datetime import datetime, timezone


EVENT_TYPES = ["product_view", "add_to_cart", "purchase"]

PRODUCTS = ["P101", "P102", "P103", "P104", "P105"]

OUTPUT_FILE = "data/events.csv"


def generate_event():
    return {
        "event_id": str(uuid.uuid4()),
        "user_id": f"U{random.randint(1001, 1100)}",
        "event_type": random.choice(EVENT_TYPES),
        "product_id": random.choice(PRODUCTS),
        "amount": round(random.uniform(100, 5000), 2),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


def main():
    os.makedirs("data", exist_ok=True)

    fields = [
        "event_id",
        "user_id",
        "event_type",
        "product_id",
        "amount",
        "timestamp"
    ]

    print("Generating e-commerce events...")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for i in range(100):
            event = generate_event()
            writer.writerow(event)

            print(f"Event {i + 1}/100: {event['event_type']}")

            time.sleep(0.1)

    print("\n100 events generated successfully!")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

