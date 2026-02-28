n = int(input("Enter a number : "))
while n>0:
    r = n%10
    if r%2!=0 or r%3!=0 or r%5!=0 or r%7!=0:
        print("Prime number : ",n)
        break
    else:
        print("Not prime")
        break