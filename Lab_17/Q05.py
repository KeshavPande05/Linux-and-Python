# **(5)Write a program to iterate over a dictionary and print the key-value pairs.**

grades = {"Aisha": "A", "Bhavesh": "B", "Chimu": "C"}

for student, grade in grades.items():
    print(f"{student}: {grade}")