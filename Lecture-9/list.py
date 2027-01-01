"""
List is a data structure which can hold multiple values and can be accessed using index 
- what is a data structure ? 
- the way data is structured in a container 
- heterogenous data i.e, data of varaious data types 
"""
# student = [] # empty list length = 0 
# print(len(student))
# print(student)
nums = [11,22,33,44,55]
student = ["Alex","Male",15,5.7]
         #   0      1     2  3 
         #   -4     -3   -2  -1 
# print(student)
# print(student[0])
# list slicing 
# print(student[0:3])
# print(student[-3])
# string is immutable and it doesn't allow assignment 
# but list is mutable it allows assignement of data 
# student[0] = "Bob"
# student[2] = 17

# print(student)

# iterating over the list without indexes 
# for data in student: 
#     print(data)

# length = len(student)
# for i in range(length): 
#     print(student[i])

# print(f"Sum: {sum(nums)}")
# print(f"Max: {max(nums)}")
# print(f"Min: {min(nums)}")

print(sorted(nums,reverse=True))