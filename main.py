string = input("Enter a string\n")
new_string = ""

for i in range(len(string)):
    new_string+=string[len(string)-i-1]

print(new_string)
