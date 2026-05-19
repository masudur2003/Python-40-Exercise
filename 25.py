
#25.Print all vowels from a given string
print("....Print all vowels from a given string....")
text = input("Enter a string: ")

vowels = "aeiouAEIOU"

for char in text:
    if char in vowels:
        print(char, end=" ")