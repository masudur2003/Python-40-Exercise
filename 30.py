
#30.Find a smallest number from a list of 10 numbers
print("......Find a largest number from a list of 10 numbers......")
numbers = []

for i in range(10):
    num = int(input("Enter number: "))
    numbers.append(num)

print(f"Smallest number is: {min(numbers)}")