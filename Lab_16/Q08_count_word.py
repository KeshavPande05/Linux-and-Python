# Question 8
# Write a script to count the number of occurrences of a word, W, in a sentence, S.

# Answer
import re

S = input("Enter a sentence: ")
W = input("Enter the word to count: ").strip()

# Count whole words, matching the exact capitalization.
words = re.findall(r"\w+", S)
print(words.count(W))
