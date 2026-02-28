a = [1,2,3,4,5,6,7]
k = 2
n = len(a)
k = k%n
b =[]
c= []
for i in range(k,n):
    b.append(a[i])

for i in range(0,k):
    b.append(a[i])


for i in range(n-k,n):
    c.append(a[i])

for i in range(0,n-k):
    c.append(a[i])


print("Rotation by right : ",c)
print("Rotation  by left  : ",b)



