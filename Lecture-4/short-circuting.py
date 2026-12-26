# c1 and c2 - we get true when both are true 
# if c1 is false you dont need to check the other condition you can directly say False 
# if c1 is true you need to check other condtion 
# this is called short circuting 

# print(1 == 1 and Name == "alex") # gives error 
# print(0 == 1 and Name == "alex") # no error 


# c1 or c2 - we get true if any one of them are true 
# c1 is false - check the other condition too 
# c1 is true - do not check for the next conditon 
# print(1 == 1 or name == "alex")
print(0 == 1 or name == "alex")