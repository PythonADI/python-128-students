menu = {"coffee": 6, "tea": 4, "cake": 9}

item = "pizza"
if item in menu:
    print(menu[item], "lari")
else:
    print("We don't have", item)

print(f"{menu.get("pizza", 0) = }")
print(f"{menu.get("pizza") = }")

# 1. 0
# 2. None
# 3. IndexError
# 4. KeyError ✅
print(f"{menu["pizza"] = }")


