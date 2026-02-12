numbers = [150, 160, 145, 170, 155]

max_val = numbers[0]
min_val = numbers[0]

for num in numbers:
    if num > max_val:
        max_val = num
    if num < min_val:
        min_val = num

print("Maximum =", max_val)
print("Minimum =", min_val)