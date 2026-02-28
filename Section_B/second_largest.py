a =  [1,2,3,4,5,6,7,8,4,5]
if a[0] > a[1]:
    largest = a[0]
    second = a[1]
else:
    largest = a[1]
    second = a[0]
for i in range(2,len(a)):
    if a[i] > largest:
        second = largest
        largest = a[i]
    elif a[i] < largest and a[i] > second:
        second = a[i]
print("Second largest is : ",second)

