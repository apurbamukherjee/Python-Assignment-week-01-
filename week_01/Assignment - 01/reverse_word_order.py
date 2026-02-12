text = input("enter a sentence: ")

words= text.split()
reverse_words= words[::-1]
result = "".join(reverse_words)

print("reverse word order: ", result)