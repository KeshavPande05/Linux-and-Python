# Question 1
# Write a script to convert the binary number B into decimal.

# Answer from the notebook
B = input("Enter the binary number: ").strip()

decimal = 0
i = 0
for bit in reversed(B):
    decimal += int(bit) * (2 ** i)
    i += 1

print(decimal)
