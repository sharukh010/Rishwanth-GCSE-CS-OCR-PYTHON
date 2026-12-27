phrase = "I love python."
# string is a sequence of characters 
# we can use index to acces individual elements  /characters in a string 
# index as number of elments to skip from left side to reach that particular character 
#  I       l   o   v   e     p  y  t  h  o  n  . - length = 13 
#  0   1   2   3   4   5  6  7  8  9  10 11 12 13<- positivie index 
# -14 -13 -12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1  <- negative index 

# print(phrase[11])

# strings are immutable i.e, you cannot edit it 
# immutable means the ability of not able to modify content inside a container 
# phrase[0] = "U" # cannot do that 
# phrase = "I updated it" # this doesn't come under editiing it will replace the string 

# imagine a box of 10 ladoos this box is sealed after keeping ladooes inside it 
# can you change the number of ladooes inside the box X no 
# this box is named with a label "my_ladooes"

# for char in phrase:
#     # print(char)
#     print(char,end=" ")

# print("I'm out of the loop")

# 9th character from the last 
# print(phrase[-9])

# range(length) -> 0 to length-1 
length = len(phrase)
for index in range(length):
    print(phrase[index])