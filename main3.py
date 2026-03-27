def add(p , q):
    return p + q

def subtract(p , q):
    return p - q

def multiply (p , q):
    return p * q

def divide(p , q):
    return p / q

print("Choose an operation: ")
print("a. ADD")
print("b. SUBTRACT")
print("c. MULTIPLY")
print("d. DIVIDE")

choose = input("Please enter your choice: ")

num1 = int(input("Please enter the first number: "))
num2 = int(input("Please enter the second number: "))

if choose =="a":
    print("Result: ", add(num1, num2))
elif choose == "b":
    print("Result: ", subtract(num1,num2))
elif choose == "c":
    print("Result: ", multiply(num1,num2))
elif choose == "d":
    print("Result: ", divide(num1,num2))
else:
    print("Incorrect input")