# Name: Sahil Raj
# Roll Number: 11250
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(operation, value, second=None):
    if operation == "add":
        return value + second
    if operation == "subtract":
        return value - second
    if operation == "multiply":
        return value * second
    if operation == "divide":
        return value / second
    if operation == "power":
        return value ** second
    if operation == "sqrt":
        if value < 0:
            raise NegativeSqrtError("Cannot calculate square root of a negative number.")
        return math.sqrt(value)
    if operation == "log":
        return math.log(value)
    if operation == "sin":
        return math.sin(math.radians(value))
    if operation == "cos":
        return math.cos(math.radians(value))
    if operation == "tan":
        return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

def run_demo():
    examples = [
        ("add", 12, 8), ("divide", 20, 4), ("power", 2, 5),
        ("sqrt", 81, None), ("log", 10, None), ("sin", 30, None),
        ("divide", 5, 0), ("sqrt", -9, None), ("log", -1, None)
    ]
    for op, a, b in examples:
        try:
            result = calculate(op, a, b)
        except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as error:
            print(f"{op}({a}, {b}) -> ERROR: {error}")
        else:
            history.append((op, a, b, result))
            print(f"{op}({a}, {b}) = {result}")
        finally:
            print(f"Audit status: processed {op}")

    print("\nValid calculation history:")
    for item in history:
        print(item)

if __name__ == "__main__":
    run_demo()
