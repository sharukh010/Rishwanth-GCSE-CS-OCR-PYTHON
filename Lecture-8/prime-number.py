number = int(input("Number: "))
is_prime = True 

for num in range(2,number): 
    if number % num == 0: 
        is_prime = False 
        break 

if is_prime: 
    print(f"{number} is prime")
else: 
    print(f"{number} is not prime")