# Expense calculator

expenses = [20,120,45,350,15,200]
total = 0
for x in expenses:
  if x>=100:
    total+=x

total = sum(x for x in expenses if x>=100)
print(f"Total expenses : {total}")

#finding average of expenses greater than or equal to 100
list_1 = []
for x in expenses:
  if x >= 100:
    list_1.append(x)
# print(list_1)

#using if else to avoid ZeroDivisionError
# if list_1:
#   average = sum(list_1)/len(list_1)
#   # print(f"Average = {average:.2f}")
#   print(average)
# else:
#   print("No expenses found.")


try:
  average = sum(list_1)/len(list_1)
  print(f"Average expense : {average:.4f}")
except ZeroDivisionError:
  print("no expenses found.")