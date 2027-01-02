# **2) Extract elements occurring more than k times**

k = 3 
result = []

for item , count in freq.items() :
    if count > k :
        result.append(item)

print(result)