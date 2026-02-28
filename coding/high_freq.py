n = input("Enter a string :  ")
f ={}
max_count = 0
max_char = ""
for i in n:
    if i in f:
        f[i] += 1
    else:
        f[i]=1
for k,v in f.items():
    if v > max_count:
        max_count = v
        max_char = k
print(f)
print(max_char)
