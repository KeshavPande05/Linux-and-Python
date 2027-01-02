# **(8)Given a dictionary with a values list, extract the key whose value has the most uniquevalues.Input: test_dict= {"Gfg":[5,7,7,7,7], "is":[6,7,7,7], "Best":[9,9,6,5,5]}**
# 
# **Output:"Best"Explanation:3 (max) unique elements, 9,6,5 of "Best"**

test_dict = {
    "Gfg": [5, 7, 7, 7, 7],
    "is": [6, 7, 7, 7],
    "Best": [9, 9, 6, 5, 5]
}
unique_count ={}
for k, v in test_dict.items():
    unique_count[k] = len(set(v))
print(unique_count)