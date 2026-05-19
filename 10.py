#10.Print the sum of the even numbers 1 to 100
print("....print the sum of the even numbers 1 to 100....")
total=0
for num in range(1, 101):
  if num % 2 == 0:
   total += num
print(f"Sum ={total}")