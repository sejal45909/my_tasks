text = input("type")
char_count = {}
for char in text:

    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

print(char_count)

if char in char_count:
    print(char)
    t = input("enter only vowels")
    for char in t:
        if char == "a" or char == "e" or char =="i" or char == "o" or char == "u":
            print(char)


x = input("enter name")

dict = {}

for cher in x:
    if cher == "a" or cher == "e" or cher == "i" or cher == "o" or cher == "u":
        print(cher)
