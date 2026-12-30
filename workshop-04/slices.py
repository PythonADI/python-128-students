runners = ['Saba', 'Eka', 'Dato', 'Nino', 'Gio', 'Ana']


# თუ ცარიელს დატოვებთ იგულისხმება რომ პირველიდან დაიწყოს
print(f"{runners[0:3] = }")
print(f"{runners[:3] = }")

# თუ ბოლოსკენ ცარიელს დატოვებთ იგულისხმება რომ ბოლომდე ავიდეს
print(f"{runners[2:len(runners)] = }")
print(f"{runners[2:] = }")

# ყოველი მეორე მორბენალი
# start:stop:step
print(f"{runners[0:len(runners):2] = }")
print(f"{runners[::2] = }")

# ყოველი მეორე მაგრამ კენტი
print(f"{runners[1::2] = }")

# print(type(runners[1::2]))
for runner in runners[1::2]:
    print(f"{runner} is drinking water")


# this creates new copy of this list
b = runners[1::2]

print(f"{b = }")

b[0] = "Elena"
print(f"{b = }")
print(f"{runners = }")

# this is not original, it's just a copy
runners_copy = runners[::]

print(f"{runners_copy is runners = }")
print(f"{runners_copy == runners = }")


print(f"{runners_copy = }")
runners_copy[0] = "Kenny"
print(f"{runners_copy = }")
print(f"{runners = }")


