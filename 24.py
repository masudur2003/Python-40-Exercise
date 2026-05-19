	
#24.Cheak if a year is leap year or not
print("....Cheak if a year is leap year or not....")
 Input year
year = int(input("Enter a year: "))

 Check leap year
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")