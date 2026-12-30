"""
loops: 
break : it will break the loop 
continue: skip an iteration anything under continue will be skipped 
functions:  
return -> in functions 
"""
# stop = int(input("Stop: "))
# for num in range(1,101): 
#     if num == stop: 
#         break 
#     print(num)

skip = int(input("Skip: "))
for num in range(1,11): 
    if num == skip: 
        continue 
    print(num)