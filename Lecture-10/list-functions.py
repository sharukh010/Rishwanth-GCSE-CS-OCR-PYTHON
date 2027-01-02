nums = [1,2,3,4,5]
# print(len(nums))

# copy will create a shallow copy of the list 
# duplicate = nums.copy() # this is like having two different lists 
# duplicate = nums # two different variables sharing same list 

# nums[0] = 10 
# print(nums,duplicate)
# # print(duplicate,nums)
# print(id(duplicate), id(nums))

# nums.append(6) # append you can add single item into the list it will added at the end of the list 
# print(nums)

duplicates = [1,1,2,2,2,3,3,3,3]
# print(duplicates.count(1)) # count is used to count the occurence of value in a list 

# duplicates.extend([10,20,30]) # adds the new list elements at the end of old list 
# print(duplicates)

# print(duplicates.index(3)) # index will return the first occurence index of that value 

# sort() -> will sort the elements in asc/desc 
# duplicates.sort()
# duplicates.sort(reverse=True)# descending order
# print(duplicates)

# nums.insert(4,6) # inserts the element at given index and shifts all the elements from index to n-1 to right side 
# print(nums)

# value = nums.pop() # removes the last element from the list 
# value = nums.pop(2)
# print(value)
# print(nums)

# remove(value) -> removes the element from the list 
# pop will take index to know which element to be removed 
# pop will return the value which is going to removed 
# remove will take the value that needs to be removed 
# remove will not return anything 
# nums.remove(3)
# print(nums) 

# "hello".replace("l","r")

# nums.clear() # remove all the elements inside a list [] 
# print(nums)

ex = [11,33,22,55,44]
ex.reverse() # it will reverse the list 
print(ex)