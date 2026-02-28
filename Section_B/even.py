a =[1,2,3,4,5,6,7,89]
count =0
for i in range(1,len(a)):
    if a[i] % 2 ==0:
        count +=1

print("Count of even numbers is : ",count)