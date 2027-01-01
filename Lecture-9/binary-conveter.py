"""
User will enter a positive integer . your task is to convert that 
integer to a binary number 

5 -> 101

123 = 1111011 

    2 | 123 - 1
    ----------- 
    2 | 61 - 1 
    -----------
    2 | 30 - 0 
    -----------
    2 | 15 - 1
    -----------
    2 | 7 - 1 
    -----------
    2 | 3 - 1 
    ----------
      | 1 
"""
number = int(input("Number: "))
binary = "" 

while number > 0: 
    remainder = number % 2 
    binary += str(remainder)
    number //= 2 
print(f"Binary: {binary[::-1]}")