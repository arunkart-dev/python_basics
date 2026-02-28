a = "I love coding"
words = a.split()
rev = ""
for i in range(len(words)-1,-1,-1):
    rev += words[i]+ " "
print(rev,sep=" ")

