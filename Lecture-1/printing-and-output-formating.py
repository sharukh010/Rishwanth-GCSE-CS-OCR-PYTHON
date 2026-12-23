name = "Alex"
age = 20
gender = "male"
height = 5.8 

"""
without using output formating: 
Alex
20
male
5.8 

using output formating: 
Name: Alex
Age: 20 years
Gender: male 
Height: 5.8 feet
"""
# without output formating 
# print(name)
# print(age)
# print(gender)
# print(height)
# calling function: function_name(arguments) 
# arguments is the data that we pass to the functions 
# you can relate functions with buttons calling function is like pressing a button 
# some functions do not require any arguments (data) just like some buttons do not ask for data 
# ex: torch light button , fan switch 
# some functions need data to call just like how some buttons need data to be pressed 
# ex: dail button we need number , search button we need text , send button we need message 
# print(name,age,gender,height) # Alex 20 male 5.8

# output formating 
# 1. using combination of string and varaibles 
# print("Name:",name)
# print("Age:",age,"years")
# print("Gender:",gender)
# print("Height:",height,"feet")

# 2. using format string 
# print("name") # name 
# print(f"{name}") # Alex
# print(f"Name: {name}")
# print(f"Age: {age} years")
# print(f"Gender: {gender}")
# print(f"Height: {height} feet")

output = f'''Name: {name}
Age: {age} years
Gender: {gender}
Height: {height} years'''
print(output)