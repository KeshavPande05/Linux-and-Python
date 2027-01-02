# **1) Frequency counter**

nums = [2,2,3,4,4,5,6,4,4,3,2,3,2,3,2,3,2,3]
freq ={}

for n in nums :
    freq[n] = freq.get(n,0) + 1 

print(freq)