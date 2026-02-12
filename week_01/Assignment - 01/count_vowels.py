text=input("enter a string: ").lower()

vowels= "aeiou"
count={}

for ch in text:
    if ch in vowels:
        if ch in count:
            count[ch]+=1
        else:
            count[ch]=1
print("vowel occurrences: ")
for v in count:
    print(v, ":", count[v])
