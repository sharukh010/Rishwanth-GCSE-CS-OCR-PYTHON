"""
int: 1,2,3,-1,-2,0
float: 1.2,-13.4,100,200
bool: True , False 
str: '123','hello','#$'


what if i take int as default datatype for input: 
- can i take int values as input? yes 
- can i take float values as input? no 
- can i take bool values as input? yes 
- True -> 1 , False -> 0 
- can i take str values as input? no (if they are not numbers)

what if i take float as default datatype for input: 
- can i take int values as input? yes 
- can i take float values as input? yes 
- can i take bool values as input? yes 
- True -> 1 , False -> 0 
- can i take str values as input? no (if they are not numbers)

what if i take bool as default datatype for input: 
- can i take int values as input? no 
- can i take float values as input? no 
- can i take bool values as input? yes 
- can i take str values as input? no

what if i take str as default datatype for input: 
- can i take int values as input? yes
- can i take float values as input? yes 
- can i take bool values as input? yes 
- can i take str values as input? yes 


Imagine a scenario where you have the following items and carry bags 
items: 
sugar 
milk 
noodles

bags: 
paper 
plastic 

paper bag :
- cannot hold milk and noodles 
- it can hold sugar 

plastic bag: 
- you can hold anything 

the program don't know what it is going to get as input from the user so it chooses str as its default container so that it can hold any data 

taking str input creates many different problems 
- you cannot work with numbers 
- you cannot work with bool 


what is the solution? 
- type casting / conversion -> converting data from one data type to the other data type 
- everydata type has its own class (assume it as function)
- int(value) -> integer value 
- float(value)-> float value 
- bool(value) -> boolean value 
- str(value) -> string value 
note: value should be compatiable with the class/data type that you want to convert to 
int("123") -> converted 
int("hello") -> cannot be converted 
int("12.34") -> cannot be converted 
int(True) -> conveted (1)


ex: 
you are getting a potato (raw form)
i) french fires -> you will cut it into rectangles 
ii) chips -> slice it into disc shape 
iii) mashed potatoes -> boil and then mash 
"""