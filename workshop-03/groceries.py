tasks = []


while True:
    task = input("Enter your task: ")
    if task == "done":
        break
    tasks.append(task)


print(tasks)