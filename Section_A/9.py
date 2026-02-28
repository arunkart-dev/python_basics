a =int(input("Enter a number : "))
fact = 1
for i in range(a):
    fact += fact*i
print("Factorial : ",fact)