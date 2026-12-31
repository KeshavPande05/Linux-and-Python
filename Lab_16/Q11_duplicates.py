# Question 11
# Write a program to print the duplicate elements in a list, L.

# Answer from the notebook
List = [12, 2,4,5,45,4,33,43,]
Duplicate = []
for i in range(len(List)):
    for j in range(i+1,len(List)):
        if List[j] == List[i] and List[i] not in Duplicate:
            Duplicate.append(List[j])
print(Duplicate)
