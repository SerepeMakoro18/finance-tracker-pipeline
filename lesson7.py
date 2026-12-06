def is_big_expense(amount):
    if amount < -300:
        return True
    else:
        return False

print(is_big_expense(-380))
print(is_big_expense(-60))
