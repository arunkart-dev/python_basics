n = int(input("Enter a number : "))
for i in range(1,n):
    for j in range(1,n):
        if j==0 or i>=j:
            print(j ,  end = " ")
    print()


