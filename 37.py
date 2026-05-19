#37.Take 5 student names and their marks,then print avarage marks 

print(".....Take 5 student names and their marks,then print avarage marks.....")

total = 0

for i in range(5):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    total += marks

average = total / 5

print(f"Average marks = {average}")