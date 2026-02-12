a= float(input("enter first number: "))
b= float(input("enter second number: "))

op = input ("enter operation(+,-,*,/): ")

if op== "+":
    print("result: ", a+b)
elif op== "-":
    print("result : ", a-b)
elif op== "*":
    print("result: ", a*b)
elif op== "/":
    if b!=0:
        print("result: ", a/b)
    else:
        print("not division by zero")
else: 
    print("invalid operations")



