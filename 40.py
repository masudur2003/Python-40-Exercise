
 #40.Take a list of numbers and create new two list :one for even numbers and one for odd numbers    
                                      
print(".....Take a list of numbers and create new two list :one for even numbers and one for odd numbers.....")

numbers = list(map(int, input("Enter numbers: ").split()))

even = []
odd = []

for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

print(f"Even numbers:{even}")
print(f"Odd numbers:{odd}")   