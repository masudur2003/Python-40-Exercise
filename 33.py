#33.Print this pattern:
   #1
   #12
   #123
   #1234
   #12345
print("......print this pattern......")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()