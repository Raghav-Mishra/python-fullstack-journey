#double list multiplier
# def double_list(numbers):
#   result = []
#   for x in numbers:
#     result.append(x*2)
#   return result

# var_1 = [2, 3, 5, 3, 8]
# var_2 = double_list(var_1)
# print(var_2)


#Area of rectangle
# def area(length, breadth):
#     result = length*breadth
#     return result

# length = int(input("Enter the length "))
# breadth = int(input("Enter the breadth "))

# sa = area(length, breadth)
# print(f"area of rectangle is: {sa}" )

#Result checker
# def result_checker(marks):
#     if marks >= 40:
#       return "pass"
#     else:
#       return "fail"

# marks = int(input("Enter your marks "))
# result = result_checker(marks)
# print(f"You are {result}")
    

''' #Greeting users
def greeting_user(name, greeting = "Namaste"):
    return f"{greeting}, {name}"

print(greeting_user("Raghav"))
print(greeting_user("Raghav", "Hello"))
'''

#Finding expenses greater than 100
def get_high_expenses(expense):
    high = []
    for items in expense:
        if items >= 100:
         high.append(items)
    return high
lists = [45, 250, 110, 320, 60, 95]
a = get_high_expenses(lists)
print(a)
b = get_high_expenses([500, 20])
print(b)