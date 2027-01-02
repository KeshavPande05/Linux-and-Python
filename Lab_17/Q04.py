# **(4) Group Anagrams**

words = ["listen", "silent", "enlist", "rat", "tar", "art"]
groups = {}

for w in words:
    key = "".join(sorted(w.lower()))
    groups.setdefault(key, []).append(w)

print(groups)