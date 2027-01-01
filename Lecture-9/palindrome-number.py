number = int(input("Number: "))
temp = number 
reverse = 0 
while temp > 0: 
    digit = temp%10 # getting the last digit 
    reverse = reverse * 10 + digit 
    temp = temp // 10 # deleting last digit 

if number == reverse: 
    print("It's a palindrome...")
else: 
    print("It's not a palindrome...")