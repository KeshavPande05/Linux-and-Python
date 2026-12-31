# Question 13
# Write a program to remove all occurrences of an element from a list, L.

# Answer from the notebook
list = [10,20,40,50,60,70,20,20]
x = 20
list_copy=list.copy()
for nums in list:
    if nums == x :
        list_copy.remove(nums)


print(list_copy)


# list = [10,20,40,50,60,70,20,20]
# x = 20
# filtered = []

# for nums in list : 
#     if nums != x :
#         filtered.append(nums)

# print(filtered)
