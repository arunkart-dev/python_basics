i = {"a":3,"b":2,"f":7,"g":8}
j = {"a":5,"l":6,"j":9,"b":9}
common_keys = []

for key in i:
    if key in j:
        common_keys.append(key)
print("Common keys : ",common_keys)

