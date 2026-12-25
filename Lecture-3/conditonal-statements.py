# if-elif-else - current class 
# match statement - next class 

# indentation , code blocks 
# code blocks - collection of lines that belong as one block 
# if multiple code lines follow same indentation they are considered as single block 
# usually we use 4spaces as indentation space from left border 


# print("hello") # part of global block 

"""syntax of if: 
if conditon: # colon specifies start of a block 
    print("hello") # part of if condition 
    # it will only gets executed when the condition is true
"""

# to check if a number is even or odd 
num = int(input("Enter a number: "))
if num % 2 == 0: 
    print("Even number..")
else: # else doesn't need any condition
    # a if statement can only have one else statement 
    # else is like end of the condition ladder 
    # if is independent on else 
    # else is dependent on if / condition  
    print("Odd number...")

print("completed..")