
#35.Create a list of 10 numbers and print sum and average of all numbers
print(".....Create a list of 10 numbers and print sum and average of all numbers.....")

numbers = list(map(int, input("Enter 10 numbers: ").split()))

sum = 0

for num in numbers:
    sum += num

avg = sum / 10

print("Sum =", sum)
print("Average =", avg)  