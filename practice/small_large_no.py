f = [1,2,3,4,5,6,7,8,9]
max_val = f[0]
small_val = f[0]
for i in range(len(f)):
    if f[i] > max_val:
        max_val = f[i]
for j in range(len(f)):
    if f[i] < small_val:
        small_val = f[i]

print("Largest number is : ",max_val)
print("Small number is : ",small_val)

print("Difference is : -------- ",max_val-small_val)