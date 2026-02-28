a = [1,2,3,4,5]
for x in a:
    if a.count(x) > 1:
        print("List not unique ")
        break
else:
 print("Unique")
