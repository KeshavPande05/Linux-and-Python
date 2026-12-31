# Question 10
# Write a program to find the even numbers in a list, L.

# Answer from the notebook
L= [12,23,4,34,53,]
even =[]
for num in L :
    if num % 2 == 0:
        even.append(num)
print(even)
