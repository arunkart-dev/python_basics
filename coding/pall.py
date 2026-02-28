n = input("Enter a string: ")
rev = ""
for i  in range(len(n)-1,-1,-1):
    rev += n[i]
if rev == n:
    print("It is pallindrome : ",n)
else:
    print("Not pallindrome : ")