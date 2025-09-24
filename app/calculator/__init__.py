# app/calculator/__init__.py
from app.operations import Operations

def run() -> None:
    print("Welcome to the Calculator (type 'q' to quit)")
    while True:
        line = input("").strip()
        if line.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        parts = line.split()
        if len(parts) != 3:
            print("Invalid input. Please follow the format: <operation> <number1> <number2>")
            continue

        op, a_str, b_str = parts
        try:
            a = float(a_str)
            b = float(b_str)
        except ValueError:
            print("Invalid input. Please follow the format: <operation> <number1> <number2>")
            continue

        try:
            op = op.lower()
            if op == "add":
                result = Operations.addition(a, b)
            elif op == "subtract":
                result = Operations.subtraction(a, b)
            elif op == "multiply":
                result = Operations.multiplication(a, b)
            elif op == "divide":
                result = Operations.division(a, b)
            else:
                print("Unknown operation")
                continue
            print(f"Result: {result}")
        except ValueError as e:
            # make sure this prints exactly what the tests look for
            print(str(e))

# wrapper name the tests expect
def calculator() -> None:
    return run()

__all__ = ["run", "calculator"]
