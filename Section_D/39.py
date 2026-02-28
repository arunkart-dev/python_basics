n  = int(input("Enter a number : "))
for i in range(n):
    for j in range(n):
        if n-i-j>0:
            print(n-i-j,end=" ")
    print()

