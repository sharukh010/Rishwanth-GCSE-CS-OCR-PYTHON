"""
one two three 
"""
GUIDE = """Usage: 
Enter the number (in words): one two three four 
o/p: 1234
Note: Every word should be seperated by spaces 
"""
print(GUIDE)
number_words = input("Enter the number (in words): ").lower().strip() # function chaining 
# input().lower() 
# user input: "Hello"
# "Hello".lower()
# "hello"
# in function chaining the functions are called in the order they are written from left to right 
digit_words = number_words.split(" ")
number = ""
"""
when you have only one string and use it inside a loop the loop will run on each and every character in the string 
when you have collection of strings this time the loop will run over all every string in the collection not every character 
"""
# print(digit_words)
for digit in digit_words: 
    match digit: 
        case "one": 
            number += "1"
        case "two": 
            number += "2"
        case "three": 
            number += "3"
        case "four": 
            nubmer += "4"
        case "five": 
            number += "5"
        case "six": 
            number += "6"
        case "seven":
            number += "7"
        case "eight": 
            number += "8"
        case "nine": 
            number += "9"
        case "zero": 
            number += "0"
        case _ : 
            print(f"Invalid digit detected: {digit}..")

print(f"Number: {number}")