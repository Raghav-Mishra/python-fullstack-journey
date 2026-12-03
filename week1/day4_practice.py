# marks = int(input("Enter your marks : "))
# if marks >= 90:
#   print("A")
# elif marks >= 75 and marks < 90:
#   print("B")
# elif marks >= 50 and marks < 75:
#   print("C")
# else :
#   print("Fail")


# numbers = [12, 7, 19, 24, 30, 5, 8]
# even_total = 0
# for x in numbers :
#     if x%2 == 0:
#         even_total += x
# print(f"The even total is : {even_total}")

# inventory = {
#     "keyboard": 12,
#     "mouse": 3,
#     "monitor": 8,
#     "usb_cable": 2,
#     "webcam": 5
# }
# for item, quantity in inventory.items():
#     if quantity < 5 :
#         print(f"Restock needed : {item} (Quantity left : {quantity})")


# correct_pin = "4321"
# entered_pin =  input("Enter your pin : ")
# while entered_pin != correct_pin :
#   print("Incorrect PIN, try again.")
#   entered_pin = input("Enter your pin : ")

# print("Access Granted.")



# attempts = 0
# max_attempts = 3
# correct_pin = "4321"
# entered_pin = ""

# while  attempts < max_attempts:
#     entered_pin = input("Enter your pin : ")
#     attempts += 1
#     if entered_pin == correct_pin:
#         print("Access Granted")
#         break
#     elif attempts == max_attempts:
#         print("You have tried maximum attempts today. Try again tomorrow.")
    
#     else:
#         print(f"Incorrect PIN, try again. You have {max_attempts - attempts} attempts left!")



# raw_users = ["Raghav_01", "", "admin user", "Priya99", "  ", "Dev_K"]
# clean_users = []
# for x in raw_users:
#   if x.strip() == "" or " " in x.strip() :
#     continue
#   clean_users.append(x.strip().lower())
# print("Clean users are : ",clean_users)


# orders = [
#     {"id": 101, "amount": 450, "status": "completed"},
#     {"id": 102, "amount": 1200, "status": "cancelled"},
#     {"id": 103, "amount": 300, "status": "completed"},
#     {"id": 104, "amount": 850, "status": "pending"},
#     {"id": 105, "amount": 600, "status": "completed"}
# ]
# total_revenue = 0
# for x in orders:
#     if x["status"] == "completed":
#         total_revenue += x["amount"]
    
# print(total_revenue)


'''
statuses = ["completed", "pending", "completed", "cancelled", "completed", "pending"]
status_counts = {}
for x in statuses:
    if x in status_counts:
        status_counts[x] += 1
    else:
        status_counts[x] = 1
print(status_counts)'''

# words = ["python", "html", "python", "css", "html", "python"]
# word_counts = {}
# for x in words :
#     if x in word_counts:
#         word_counts[x] += 1
#     else:
#         word_counts[x] = 1
# print(word_counts) 


# logs = [
#     {"endpoint": "/login", "status": 200, "ms": 120},
#     {"endpoint": "/orders", "status": 500, "ms": 80},
#     {"endpoint": "/profile", "status": 200, "ms": 650},
#     {"endpoint": "/items", "status": 200, "ms": 210},
#     {"endpoint": "/checkout", "status": 404, "ms": 45},
#     {"endpoint": "/search", "status": 200, "ms": 920}
# ]

# summary = {"ok": 0, "slow": 0, "error": 0}
# for x in logs:
#   if x["status"] != 200:
#     summary["error"] += 1
#   elif x["ms"] > 500:
#     summary["slow"] += 1
#   else:
#     summary["ok"] += 1
# print(summary)


# logs = [
#     {"endpoint": "/login", "status": 200, "ms": 120},
#     {"endpoint": "/orders", "status": 500, "ms": 80},
#     {"endpoint": "/profile", "status": 200, "ms": 650},
#     {"endpoint": "/items", "status": 200, "ms": 210},
#     {"endpoint": "/checkout", "status": 404, "ms": 45},
#     {"endpoint": "/search", "status": 200, "ms": 920}
# ]

# failed_endpoints = []
# for x in logs:
#   if x["status"] != 200:
#     failed_endpoints.append(x["endpoint"])
# print(failed_endpoints)


# logs = [
#     {"endpoint": "/login", "status": 200, "ms": 120},
#     {"endpoint": "/orders", "status": 500, "ms": 80},
#     {"endpoint": "/profile", "status": 200, "ms": 650},
#     {"endpoint": "/items", "status": 200, "ms": 210},
#     {"endpoint": "/checkout", "status": 404, "ms": 45},
#     {"endpoint": "/search", "status": 200, "ms": 920}
# ]

# slowest = logs[0]
# for x in logs:
#   if x["ms"] > slowest["ms"]:
#     slowest = x
# print(f" Slowest Endpoint = {slowest["endpoint"]} : {slowest["ms"]}")


# tasks = ["Learn Git", "Practice Loops", "Build Functions", "Start Django"]
# for index, x in enumerate(tasks, start=1):
#   print(f"{index}. {x}")


# teams = {
#     "Backend": ["Raghav", "_Amit", "Neha"],
#     "Frontend": ["Priya", "Karan"],
#     "DevOps": ["_Vikram", "Sonal"]
# }
# for branch, names in teams.items():
#   for person in names:
#     if "_" in person:
#       continue
#     print(f"{branch} : {person}", end=", ")


# for row in range(1,5):
#   for col in range(row):
#     print("* ", end="")
#   print()


# for row in range(4, 0, -1):
#   for col in range(row):
#     print("* ", end="")
#   print()


for row in range(1,6):
  for col in range(1,6):
    print(row*col, end="\t")
  print()