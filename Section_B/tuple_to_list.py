t1 = (1,2,3,4,5,6,7,8,12,3,4,5,6,7)
g = list(t1)
print(g)
print("Using set : ",set(g))
duplicates = []
for x in g:
    if x  not in duplicates:
        duplicates.append(x)
print("Using list : ",duplicates)