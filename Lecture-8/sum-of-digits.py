number = int(input("Number: "))
# 123 
# 123 % 10 -> 3 
# if you need last digit you should perform % 10 
# 234 % 10 -> 4 
# 123 // 10 -> 12 
# if you need delete the last digit you should perform // 10 
total = 0 
while number > 0: 
    digit = number % 10 # getting last digit 
    total += digit 
    number = number // 10  # deleting last digit 

print(f"Digit sum: {total}")
    