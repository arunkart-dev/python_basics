d = [1,2,3,4,5,6,1,2,3,4,5,6]
e = {}
for x in d:
    if x in e:
        e[x] += 1
    else:
        e[x] = 1
print(e)

