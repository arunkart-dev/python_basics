n = int(input("Enter a number : "))
temp = n
even = 0
while temp > 0:
    digit = temp%10
    if digit%2==0:
        even+=1
    temp = temp//10
print("Even digits  : ",even)
