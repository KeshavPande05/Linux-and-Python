# **(9)Remove all duplicate words from a given sentence using a dictionary. (Hint: Use the set() function might be useful here.)**

sentence = "this is a test and this test is simple"
words = sentence.split()

seen = dict.fromkeys(words)
result =" ".join(seen.keys())
print(result)

sentence = "this is a test and this test is simple"
words = sentence.split()

unique_words = {}
for word in words:
    if word not in unique_words:
        unique_words[word] = True

result = " ".join(unique_words.keys())
print(result)  # "this is a test and simple"