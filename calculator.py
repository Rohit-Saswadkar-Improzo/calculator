def calculator(a, b, operation):
    """Basic calculator: add, subtract, multiply, or divide two numbers."""
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            return "Error: cannot divide by zero"
        return a / b
    else:
        return "Error: unknown operation. Use +, -, *, or /"


def main():
    print("Simple Calculator")
    print("Operations: +  -  *  /")
    print("Type 'q' to quit.\n")

    while True:
        user_input = input("Enter first number (or q to quit): ").strip()
        if user_input.lower() == "q":
            print("Goodbye!")
            break

        try:
            a = float(user_input)
            b = float(input("Enter second number: ").strip())
            operation = input("Enter operation (+, -, *, /): ").strip()
        except ValueError:
            print("Please enter valid numbers.\n")
            continue

        result = calculator(a, b, operation)
        print(f"Result: {result}\n")
        print("Type 'q' to quit or continue with another cal culation.\n")

if __name__ == "__main__":
    main()
