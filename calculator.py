
# Calculator 

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
opt = input("Enter operation (+, -, *, /): ")

if opt == "+":
    print(a + b)
elif opt == "-":
    print(a - b)
elif opt == "*":
    print(a * b)
elif opt == "/":
    if b != 0: #to prevent traceback error for some reason
        print(a / b)
    else:
        print("Error! Zero? Really?")
else:
    print("Invalid operation")
