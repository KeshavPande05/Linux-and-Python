string = input("Emter the text : ")
print(string[::2])

for i in range(0, len(string), 2):
    print(string[i])