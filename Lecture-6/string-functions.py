phrase = "python"

# casing related functions 
print(phrase.lower()) # the text into lower case 
print(phrase.upper()) # the text into upper case 
print("HeLLo".casefold()) # it is similar to lowercase 
print("harry potter".title()) # it will convert starting letter of every word to capital 
# Harry Potter 
print("harry potter".capitalize()) # it will only convert the starting letter to capital 
# Harry potter 


# checking realted functions 
print("hello".islower()) # true if it is in lower case 
print("HELLO".isupper()) # true if it is in upper case 
print("1234".isnumeric()) # true if the string is a number 
# 123A -> false 
print("1234".isdigit()) # true if the string only contains digit
print("hello".isalpha()) # true if the string only has alphabets 
# ex: i love python -> return false becasue " " is not a alphabet 
print("123abc".isalnum()) # true if the string is a combination of alphabets and numbers 


# string editing 
print("              hello              ".strip()) # removes leading and trailing space 
# hello 

# string operations 
print("i love python and its easy to write python programs".find("python")) 
# the find will only get me the index of first occurence 
# if the substring is part of the main string then you will get the index or else 
# you'll get -1 

# print("I love python".index("java"))
# it will give error if your trying find a substring which is not part of the main string 

# print("hello how are you".replace("h","b"))

print(",".join(("alex","bob","charlie","david","elena")))

print("alex,bob,charlie,david,elena".split(","))