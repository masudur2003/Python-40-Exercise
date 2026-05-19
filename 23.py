
#23.Find the largest number among three numbers
print("....Find the largest number among three numbers....")           
 Input three numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

 Check the largest number
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

 Output
print(f"The largest number is: {largest}")