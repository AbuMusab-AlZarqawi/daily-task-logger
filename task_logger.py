from datetime import datetime

task = input("Enter today's task: ")

with open("tasks.txt", "a") as file:
    file.write(f"{datetime.now()} - {task}\n")

print("Task saved successfully ✅")

