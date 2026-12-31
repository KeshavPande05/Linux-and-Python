# Question 11
# Write a program to subtract two matrices, m1 and m2, using a list of lists.

# Answer from the notebook
a = [[1,2,3],[4,5,6]]
b = [[7,8,9],[10,11,12]]

rows = len(a)
cols = len(a[0])
result = []

for i in range(rows):
    row = []
    for j in range(cols) :
        value = a[i][j] - b[i][j]
        row.append(value)
    result.append(row)
print(result)
