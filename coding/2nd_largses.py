n = [3, 7, 2, 9, 9, 5,8]
if n[0] > n[1]:
    large = n[0]
    second = n[1]
else:
    large = n[1]
    second = n[0]
for i in  n:
    if i > large:
        second = large
        large = i
    elif i < large and i > second:
        second = i
print(second)

