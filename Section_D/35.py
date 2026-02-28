n = int(input("Enter a number : "))
for i in range(n):
    for j in range(2*n-1):
        if j < n - i - 1 or j > n+i - 1:
            print(" ", end=' ')
        else:
            print("*", end=' ')
    print()
