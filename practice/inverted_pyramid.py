n = int(input("Enter a number : "))
for i in range(n):
    for j in range(2*n-1):
        if i>j or j>(2*n-2-i):
            print(" ",end=" ")
        else:
            print("%",end=" ")
    print()