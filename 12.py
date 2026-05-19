#12.Multiplication table of any numbers
print("....Multiplication table of any numbers....")  
 #Take input from users
number=int(input("Enter a number: "))
#Print Multipliction of table
for i in range(1, 11):
	print(number, "x", i, "=", number*i)
	