# Question 12
# Write a program to extract elements of a list, if it occurs more than k times.

# Corrected answer
# More than k excludes elements appearing exactly k times.
a = [1,2,2,2,3,3,3,4,3,23,2,2,3,2,4,2,23,2,3,2]
result = []
k = 3
for nums in a : 
    counts = 0
    for x in a : 
        if x == nums :
            counts += 1
    if counts > k and nums not in result:
        result.append(nums)

print(result)


# Original notebook answer for reference
# a = [1,2,2,2,3,3,3,4,3,23,2,2,3,2,4,2,23,2,3,2]
# result = []
# k = 3
# for nums in a : 
#     counts = 0
#     for x in a : 
#         if x == nums :
#             counts += 1
#     if counts >= k and nums not in result:
#         result.append(nums)

# print(result)
