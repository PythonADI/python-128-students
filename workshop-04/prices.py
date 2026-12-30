# names = ["coffee", "tea", "cake"]
# prices = [6, 4, 9]

# print(f"{names[0]} costs {prices[0]}")
# print(f"{names[1]} costs {prices[1]}")

menu = {
    "coffee": 6,
    "tea": 4,
    "cake": 9
}
menu.pop("biscuit")
print(menu["tea"])