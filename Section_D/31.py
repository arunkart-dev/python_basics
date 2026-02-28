n = int(input("Enter a number : "))
for i in range(n):
    for j in range(n):
         if  j==0 or i>=j:
             print("*",end=" ")
    print()