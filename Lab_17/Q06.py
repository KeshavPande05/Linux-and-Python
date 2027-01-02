# **(6)Write a program to sum all the values of a dictionary.**

scores = {"math": 85, "science": 92, "english": 78, "history": 88}
total_marks = 0
for subject , marks in scores.items():
    total_marks += marks

print(f"total marks :{total_marks}")