price = 12
quantity = 3

print(quantity)

total = price * quantity
print("Total:", total)

price = 10
# bug
total = price * quantity

print("New total:", total)