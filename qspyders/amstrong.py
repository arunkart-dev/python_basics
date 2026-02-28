n = int(input("Enter a number : "))

sum = 0
temp=n
while n > 0:
    digit = n%10
    sum = sum+digit**3
    n = n//10
print(sum)
if temp == sum:
    print("Amstrong")
else:
    print("Not amstrong")

