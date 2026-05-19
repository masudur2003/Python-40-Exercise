
#36.Count how many numbers are grater than 50 in list
print(".....Count how many numbers are grater than 50 in list.....")

numbers = list(map(int, input("Enter numbers: ").split()))

count = 0

for num in numbers:
    if num > 50:
        count += 1

print(f"Numbers greater than 50:{count}")