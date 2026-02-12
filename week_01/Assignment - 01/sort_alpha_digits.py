text= input("enter a string: ")

alphabets= ""
digits = ""

for ch in text:
    if ch.isalpha():
        alphabets+= ch
    elif ch.isdigit():
        digits+= ch
        
alphabets="".join(sorted(alphabets))
digits ="".join(sorted(digits))
        
result= alphabets+ digits
print("sorted string is: ", result)