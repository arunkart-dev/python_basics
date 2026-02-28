k = [3,1,2]
is_sorted = True
for i in range(len(k)-1):
    if k[i] > k[i+1]:
        is_sorted = False
        break
if is_sorted:
    print("Sorted..")
else:
    print("Not sorted")
