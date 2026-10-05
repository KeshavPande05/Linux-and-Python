string = input("Enter a string ")

start = 0
end = len(string) - 1

while start <= end and string[start] == " ":
    start += 1

while end >= start and string[end] == " ":
    end -= 1

result = ""

for i in range(start, end + 1):
    result += string[i]

print(result)

result = ""
for i in string:
    if i != " ":
        result += i
print(result)
# To remove all spaces
print(string.strip())

