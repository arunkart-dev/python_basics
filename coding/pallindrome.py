n = input("Enter a number : ")
rev = ""
temp = n
for i in range(len(n)-1,-1,-1):
    rev += n[i]
print(rev)
if rev == temp:
    print("Pallindrome !")
else:
    print("Not pallinrome : !")