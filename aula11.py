def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def subtract(a, b):
    return a - b

def divide (a, b):
    return a / b

first = int(input("first number: "))
second = int(input("second number: "))
operator = input("operator(+, -, *, /): ")

if operator == "+":
    result = add(first, second)
elif operator == "-":
    result = subtract(first, second)
elif operator == "*":
    result = multiply(first, second)
elif operator == "/":
    result = divide(first, second)
else:
    result = "invalid operator" 

print(result)