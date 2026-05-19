
#26.Count vowels and consonants in a string
print("....Count vowels and consonants in a string....")
text = input("Enter a string: ")

vowel = 0
consonant = 0

for i in text.lower():
    if i in "aeiou":
        vowel += 1
    elif i.isalpha():
        consonant += 1

print(f"Vowels: {vowel}")
print(f"Consonants: {consonant}")