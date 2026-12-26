names = ["Nika", "Nika", "George", "x", "Nika", "George", "Nika",]
# index - numbers that starts from 0

print(names)
# length - len
print(len(names))

print(names[0])
print(names[4])



print(names[-1])
print(names[-2])

# print(100 / 2)
# print(names / 2)
print(type((len(names) - 1) / 2))
print(int((len(names) - 1) / 2))
mid = (len(names) - 1) // 2
print("Cneter element(s):")
if len(names) % 2 == 0:
    print(names[mid])
    print(names[mid + 1])
else:
    print(names[mid])

# error
# print(names["Nika"])

print(names.index("Nika"))
print("Nika" in names)
print("Luka" in names)


# print(names[270])
print(names[-270])
