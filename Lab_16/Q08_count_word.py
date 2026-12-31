# Question 8
# Write a script to count the number of occurrences of a word, W, in a sentence, S.

# Corrected answer
# The original checks for anagrams.
import re

S = input("Enter a sentence: ")
W = input("Enter the word to count: ").strip()

# Count whole words, matching the exact capitalization.
words = re.findall(r"\w+", S)
print(words.count(W))


# Original notebook answer for reference
# def is_anagram(a, b):
#     a_clean = list(a.replace(" ", "").lower())
#     b_clean = list(b.replace(" ", "").lower())

#     if len(a_clean) != len(b_clean):
#         return False, [], a_clean

#     common = []
#     uncommon = []
#     remaining_b = b_clean.copy()

#     for ch in a_clean:
#         if ch in remaining_b:
#             common.append(ch)
#             remaining_b.remove(ch)
#         else:
#             uncommon.append(ch)

#     is_match = len(uncommon) == 0 and len(remaining_b) == 0
#     return is_match, common, uncommon


# s1 = input("Enter the first string ").strip()
# s2 = input("Enter the second string ").strip()

# result, common, uncommon = is_anagram(s1, s2)
# print(f"Result anagram is {result}")
# print("Matched from A: ", common)
# print("Unmatched from A:", uncommon)
