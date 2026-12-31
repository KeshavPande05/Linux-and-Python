# Question 15
# Write a program to extract words from a string list, L whose first character is k.

# Answer from the notebook
list = ["Hello","Hi","Humpty","Devil"]
letter = "H"
filtered = []
for i in list  :
        if i[0] == letter :
            filtered.append(i)

print(filtered)
