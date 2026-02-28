n = input("Enter a String : ")
vowels = ['a','e','i','o','u']
consoants = []
vowel = []
vowel_count = 0
c_count = 0

for i in n:
    if i in vowels:
        vowel.append(i)
        vowel_count+=1
    else:
        consoants.append(i)
        c_count +=1
print(vowel)
print(vowel_count)
print(consoants)
print(c_count)


