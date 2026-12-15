
import csv
from collections import Counter

# Read the events file
with open("data/events.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    events = list(reader)

# Count events
event_counts = Counter(event["event_type"] for event in events)

print("\n===== EVENT ANALYSIS =====")
print("Total events:", len(events))

print("\nEvent type counts:")
for event, count in event_counts.items():
    print(event, ":", count)

# Analyse purchases
purchases = [
    event for event in events
    if event["event_type"] == "purchase"
]

revenue = sum(float(event["amount"]) for event in purchases)

print("\nTotal purchases:", len(purchases))
print("Total revenue:", round(revenue, 2))

# Save summary
with open("data/event_summary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Event Type", "Count"])
    for event, count in event_counts.items():
        writer.writerow([event, count])

print("\nSummary saved to data/event_summary.csv")
# Calculate revenue for each product
product_revenue = {}

for event in purchases:
    product = event["product_id"]
    amount = float(event["amount"])

    product_revenue[product] = product_revenue.get(product, 0) + amount

print("\nRevenue by product:")

for product, revenue in product_revenue.items():
    print(product, ":", round(revenue, 2))
# Customer-wise purchase analysis
customer_spending = Counter()

for event in purchases:
    customer_spending[event["user_id"]] += float(event["amount"])

print("\nTop 5 Customers by Spending:")

for customer, spending in customer_spending.most_common(5):
    print(f"{customer}: {spending:.2f}")
    # Product popularity analysis
product_views = Counter()
product_carts = Counter()
product_purchases = Counter()

for event in events:
    product = event["product_id"]

    if event["event_type"] == "product_view":
        product_views[product] += 1

    elif event["event_type"] == "add_to_cart":
        product_carts[product] += 1

    elif event["event_type"] == "purchase":
        product_purchases[product] += 1

print("\n===== PRODUCT POPULARITY =====")

print("\nProduct Views:")
for product, count in product_views.most_common():
    print(product, ":", count)

print("\nProduct Add-to-Cart:")
for product, count in product_carts.most_common():
    print(product, ":", count)

print("\nProduct Purchases:")
for product, count in product_purchases.most_common():
    print(product, ":", count)
    # Daily revenue analysis
daily_revenue = Counter()

for event in purchases:
    date = event["timestamp"].split("T")[0]
    daily_revenue[date] += float(event["amount"])

print("\n===== DAILY REVENUE =====")

for date, revenue in sorted(daily_revenue.items()):
    print(date, ":", round(revenue, 2))
    # Save daily revenue report
with open("reports/daily_revenue.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Date", "Total Revenue"])

    for date, revenue in sorted(daily_revenue.items()):
        writer.writerow([date, round(revenue, 2)])

print("\nDaily revenue report saved to reports/daily_revenue.csv")
# Save customer spending report
with open("reports/customer_spending.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Customer ID", "Total Spending"])

    for customer, spending in customer_spending.most_common():
        writer.writerow([customer, round(spending, 2)])

print("\nCustomer spending report saved to reports/customer_spending.csv")