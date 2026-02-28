n = [1,2,3,4,5,66,7,8,8,9]
res = {"even":[],"odd":[]}
for x in n:
    if x%2 ==0:
        res['even'].append(x)
    else:
        res['odd'].append(x)
print(res)

