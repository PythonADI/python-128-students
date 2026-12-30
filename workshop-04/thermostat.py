# როგორ ვუთხრა ჩემს პროგრამას ამ მომენტში რა წერია თერმოსტატზე?
temperature = float(input("What's written on thermostat: "))


print("Thermostat Reading:", temperature)
# print(type(temperature))

while temperature < 20:
    temperature = temperature + 1
    print(temperature)

while temperature > 23:
    temperature = temperature - 1
    print(temperature)
    
# if temperature > 23:
#     temperature = temperature - 1
# elif temperature < 20:
#     temperature = temperature + 1

# print(temperature)