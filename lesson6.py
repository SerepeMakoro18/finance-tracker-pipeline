transaction = {
    "date": "2026-12-03",
    "description": "Taxi",
    "amount": -60,
    "category": "Transport",
}

print(transaction)
print(transaction["description"])

transaction["amount"] = -75
transaction["paid_with"] = "Cash"

print(transaction)

for key, value in transaction.items():
    print(f"{key}: {value}")
