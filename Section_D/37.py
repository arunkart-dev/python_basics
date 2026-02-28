n = int(input("Enter a number : "))
for i in range(n):
    for j in range(n):
        if j>i:
            print(" ",end=" ")
        else:
            print(chr(65+j),end=" ")
    print()
