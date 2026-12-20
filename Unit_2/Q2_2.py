# Name: Sahil Raj
# Roll Number: 11250
# Unit: 2
# Question Number: 2.2

operations_executed = 0

def track_operation():
    global operations_executed
    operations_executed += 1

def fibonacci(n):
    track_operation()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    track_operation()
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    track_operation()
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    track_operation()
    return f"{message}, {name}!"

def main():
    numbers = [12, -4, 7, 2, -9, 10, 5]
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    transformed = list(map(lambda x: round((x * 0.90) ** 2, 2), evens))

    print("Fibonacci (first 8):", [fibonacci(i) for i in range(8)])
    print("Factorial of 5:", factorial(5))
    print("Recursive sum:", recursive_sum([1, 2, 3, 4, 5]))
    sorted_values = sorted([2, 4, 6, 8, 10, 12])
    print("Binary search for 8:", recursive_binary_search(sorted_values, 8))
    print(greet())
    print(greet(message="Hello", name="Sahil"))  # keyword arguments
    print("Original list:", numbers)
    print("Non-negative values:", clean)
    print("Even values:", evens)
    print("Discounted then squared values:", transformed)
    print("Global operation count:", operations_executed)

if __name__ == "__main__":
    main()
