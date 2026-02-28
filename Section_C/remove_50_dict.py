a = {'a':12,'b':56,'c':67,'d':45,'e':90}
res = {}
for k,v in a.items():
    if v>=50:
        res[k] = v
print(res)