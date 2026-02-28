a = [1,2,3,4,5,6,7,8]
first = a[0]
b = []
for i in a:
    if b[i] not in a:
        b.extend(a)
print(b)
