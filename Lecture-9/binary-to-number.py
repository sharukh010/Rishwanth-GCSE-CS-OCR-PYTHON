binary = input("Binary Number: ")[::-1]
"""
1 0 1 1
0 1 2 3 

1 1 0 1 
0 1 2 3 
first * 2^3 
last * 2^0

range()

"""
length = len(binary)
number = 0 
for index in range(length): # 0 to length - 1
    bit = int(binary[index])
    number = number+bit*(2**index)

print(f"Number: {number}")

"""
1011 <- binary 
1101 
4 <- length 
0 1 2 3
number = 0 

Binary: 1101 

index = 0 
bit = 1 
power = 2^0 = 1 
number = number + bit * power 
       = 0 + 1 * 1 = 1 
number = 1 

index = 1 
bit = 1 
power = 2^1 = 2
number = number + bit * power 
       = 1 + 1 * 2 = 1 + 2 = 3 


index = 2 
bit =  0 
power = 2^2 =  4 
number = number + bit * power 
       = 3 + 0 * 4
       = 3 

index = 3 
bit = 1 
power = 2^3 = 8 
number = number + bit * power = 3 + 1 * 8 
       = 3 + 8 = 11  

1011 -> 11 
"""