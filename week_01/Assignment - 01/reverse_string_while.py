text = input("enter a string: ")

i = len(text)-1
reverse_text = ""

while i>= 0:
    reverse_text+= text[i]
    i-= 1
    print("reverse string is :", reverse_text)