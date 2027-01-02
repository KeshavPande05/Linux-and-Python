# **(7) Write a program to find the maximum and minimum values of a dictionary.**

scores = {"math": 85, "science": 92, "english": 78, "history": 88}
items = list(scores.items())
print(items)

max_key,max_value = items[0]
min_key,min_value = items[0]

for k, v in items[1:]:
    if v > max_value:
        max_key,max_value = k,v
    if v <  min_value :
        min_key,min_value = k,v

print(f"maximum {max_key} : {max_value}")
print(f"maximum {min_key} : {min_value}")

