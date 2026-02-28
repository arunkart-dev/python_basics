a = [1,2,3,4,5,7,8]
b = len(a)
sum = 0
for x in a:
    sum += x
print(sum)
n = b+1
c = n*(n+1)//2
d = c - sum
print("Missing numbers : ",d)