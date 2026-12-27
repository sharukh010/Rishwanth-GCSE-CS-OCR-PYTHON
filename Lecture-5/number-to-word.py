"""
sample input: 
1234

sample output: 
one two three four 

first we will try to convert single digit to word 
then we will apply it to convert whole number to word 
"""
number = input("Number: ")
word = "" 
for digit in number: 
    match digit: 
        case '1': 
            word += "one"
        case '2': 
            word += "two"
        case '3':
            word += "three"
        case '4':
            word += "four"
        case '5': 
            word += "five"
        case '6': 
            word += "six"
        case '7': 
            word += "seven"
        case '8': 
            word += "eight"
        case '9': 
            word += "nine"
        case '0': 
            word += "zero"
        case _: 
            print("Invalid digit..")
    word += " "
print("Words:",word.title()) # it converts starting character of every word to capital 