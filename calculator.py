def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero is not allowed."
    return x / y

def main():
    print("Welcome to the CLI Calculator!")
    print("Available operations: add, subtract, multiply, divide")
    print("Type 'exit' to quit the calculator.\n")

    while True:
        operation = input("Enter operation (add/subtract/multiply/divide): ").lower()

        if operation == "exit":
            print("Thank you for using the calculator. Goodbye!")
            break

        if operation not in ["add", "subtract", "multiply", "divide"]:
            print("Invalid operation. Please try again.\n")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.\n")
            continue

        if operation == "add":
            result = add(num1, num2)
        elif operation == "subtract":
            result = subtract(num1, num2)
        elif operation == "multiply":
            result = multiply(num1, num2)
        elif operation == "divide":
            result = divide(num1, num2)

        print(f"Result: {result}\n")

if __name__ == "__main__":
    main()
