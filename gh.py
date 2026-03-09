def add (a, b):
    return a + b


def subtract (a, b):
    return a - b


def multiply (a, b):
    return a * b


def divide (a, b):
    if b == 0:
        return "error: division by zero"
    return a / b

while True:

    print("\n=== Calculator ===")
    print("1 - add")
    print("2 - subtract")
    print("3 - multiply")
    print("4 - divide")
    print("q - quit")

    choice = input("choice operation: ")

    if choice == 'q':
        print("good bye!")
        break

    a = float(input("first number: "))
    b = float(input("second number: "))

    if choice == '1':
        result = add(a, b)

    elif choice == '2':
        result = subtract(a, b)

    elif choice == '3':
        result = multiply(a, b)

    elif choice == '4':
        result = divide(a, b)

    else:
        print("unknown operation")
        continue   

    print("result:", result)