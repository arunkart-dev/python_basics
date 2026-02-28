f = [1,1,2,2,2,3,4,6]
freq = {}
most_repeated = None
max_count = 0
for x in f:
    freq[x] = freq.get(x,0)+1
    if freq[x] > max_count:
        max_count = freq[x]
        most_repeated = x
print("Most repeated : ",most_repeated)