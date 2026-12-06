amounts = [3000, -300, -60, -100]

for amount in amounts:
    print(f"Transaction: R{amount}")

total = 0
for amount in amounts:
    total = total + amount

print(f"Total: R{total}")