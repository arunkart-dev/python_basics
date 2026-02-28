n = int(input("Enter a number : "))
temp = n
amst = 0
while temp > 0:
    digit = temp%10
    amst += digit**3
    temp = temp//10
if amst == n:
    print("Amstrong number : ",amst)
else:
    print("Not Amstrong number : ",amst)
