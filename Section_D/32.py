n = int(input("Enter a number : "))
for i in range(n):
    for j in range(n):
        if i == 0 or j>=i:
            print("*",end=" ")
    print()
