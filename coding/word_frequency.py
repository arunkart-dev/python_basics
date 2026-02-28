a = "I love python python is easy "
max_count = 0
max_char = ""
word = a.split()
w = {}
for i in word:
    if i in w:
        w[i]+=1
    else:
        w[i] = 1

for k,v in w.items():
    if v > max_count:
        max_count = v
        max_char = k
print("Frequency is : ",w)
print(max_char)
print(max_count)