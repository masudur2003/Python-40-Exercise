#28.Reverse a string using loop (without using slicing)
print(".....Reverse a string using loop (without using slicing).....")
text = input("Enter a string: ")

reverse = " "

for char in text:
    reverse = char + reverse

print(f"Reversed string: {reverse}")