n = int(input("Enter a number : "))
count = 1
for i in range(n):
    for j in range(1,n):
        if j<=i:
            print(count,end=" ")
            count += 1
        else:
            print(" ",end=" ")
    print()
