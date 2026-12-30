number = int(input("Number: "))
"""
1234 -> 4321

reverse = 0 
reverse = 0 * 10 + 4 = 4 
reverse = 4*10 + 3 = 43
reverse = 43 * 10 + 2 = 432 
reverse = 432 * 10 + 1 = 4321  

#H.W. 
write a program to find out weather a number is palindrome or not 
ex: 121,12321,1001,
"""
reverse = 0 
while number > 0: 
    digit = number % 10 
    reverse = reverse * 10 + digit 
    number = number // 10 

print(reverse)