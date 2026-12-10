from datetime import datetime

print("Hello, GitHub!")
print("Daily GitHub Contribution")
print("Date:", datetime.now().strftime("%Y-%m-%d"))

with open("data.txt", "a") as file:
    file.write(f"Contribution updated: {datetime.now()}\n")