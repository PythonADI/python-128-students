user_input = None


print(type(user_input))

# write better of version of this code
while user_input is None:
    print("Please enter something!")
    user_input = input("Enter something: ")
    user_input = None if not user_input else user_input

# print(type(user_input))
print("" is None)
