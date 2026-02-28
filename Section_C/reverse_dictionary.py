g = {"a":1,"b":2,"c":3}
r ={}
for key,value in g.items():
    r[value] = key
print(r)
