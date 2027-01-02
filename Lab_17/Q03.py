# **(3)Invert a dictionary (swap keys and values)**

grades = {"Aisha ":"A", "Bhavesh":"B", "Chimu":"C"}

by_grade = {}

for student_names , grade in grades.items():
    by_grade.setdefault(grade, []).append(student_names)

print(by_grade)