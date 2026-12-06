amounts = [3000, -380, -60, -100, 0]

for amount in amounts:
    if amount > 0:
        print(f"R{amount} is income")
    elif amount < 0:
        print(f"R{abs(amount)} is an expense")
    else:
        print("Nothing happened")