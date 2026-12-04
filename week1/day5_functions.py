# def calculate_bill(amount, tax = 10, discount = 0):
#   amount -= discount
#   sur_charge = (amount * tax)/100
#   amount += sur_charge
#   return round(amount, 2)

# # value = int(input("Enter the price : "))
# # final_price = calculate_bill(value, 20, 10)
# # print(final_price)

# print(calculate_bill(1000))
# print(calculate_bill(1000, discount=200))
# print(calculate_bill(500, tax=5, discount=50))


# def analyze_scores(scores):
#   if not scores:
#       return None
#   max_num = scores[0]
#   min_num = scores[0]
#   total = 0
#   for x in scores:
#     if x > max_num:
#       max_num = x
#     if x < min_num:
#       min_num = x
#     total += x
#   average = round(total/len(scores), 2)
#   return max_num, min_num, average

# empty = []
# nums = [78, 92, 45, 88, 61] 
# high, low, average = analyze_scores(nums)
# print(f"High : {high}, Low : {low}, Average : {average}")
# new = analyze_scores(empty)
# print(new)



# def clean_username(name):
#   username = name.strip().lower()
#   if len(username) < 3:
#     return "Invald"
#   return username

# x = clean_username("  RaGhAv_01  ")
# y = clean_username("  ab ")
# z = clean_username("   ")
# print(x)
# print(y)
# print(z)




# def get_even_numbers(num):
#   even_num = []
#   for x in num:
#     if x % 2 == 0:
#       even_num.append(x)
#   return even_num

# even = get_even_numbers([11, 24, 37, 42, 50, 63])
# print(even)



'''
def check_stocks(store, objects = ""):
    if objects not in store:
      return "Not found"
    quantity = store.get(objects)
    if quantity == 0:
       return "Out of stock"
    return f"{quantity}"                                         

store = {"pen": 12, "notebook": 0, "eraser": 5}
print(check_stocks(store, "pen"))       
print(check_stocks(store, "notebook")) 
print(check_stocks(store, "marker"))
'''


def apply_coupon(price, coupon_code):
  if coupon_code == "SAVE10":
    return price*0.90
  if coupon_code == "FLAT50":
    return max(0, price - 50)
  return price
def checkout(cart_prices, coupon_code=""):
  total = sum(cart_prices)
  final = apply_coupon(total, coupon_code)
  return round(final, 2)

print(checkout([200, 150, 50]))            
print(checkout([200, 150, 50], "SAVE10"))  
print(checkout([200, 150, 50], "FLAT50"))