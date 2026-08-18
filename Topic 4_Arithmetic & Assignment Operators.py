# 4. Arithmetic & Assignment Operators
# This file demonstrates arithmetic and assignment operators in Python.

print("Arithmetic & Assignment Operators in Python")
print("=" * 50)

# Arithmetic Operators
print("\n1. Arithmetic Operators:")
a = 10
b = 3

print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")   # Addition
print(f"a - b = {a - b}")   # Subtraction
print(f"a * b = {a * b}")   # Multiplication
print(f"a / b = {a / b}")   # Division (float)
print(f"a // b = {a // b}") # Floor division
print(f"a % b = {a % b}")   # Modulus (remainder)
print(f"a ** b = {a ** b}") # Exponentiation

# More examples with floats
x = 7.5
y = 2.5
print(f"\nWith floats: x = {x}, y = {y}")
print(f"x / y = {x / y}")
print(f"x // y = {x // y}")  # Floor division with floats
print(f"x % y = {x % y}")    # Modulus with floats

# Assignment Operators
print("\n2. Assignment Operators:")
counter = 0
print(f"Initial counter: {counter}")

counter += 5  # Same as counter = counter + 5
print(f"After counter += 5: {counter}")

counter -= 2  # Same as counter = counter - 2
print(f"After counter -= 2: {counter}")

counter *= 3  # Same as counter = counter * 3
print(f"After counter *= 3: {counter}")

counter /= 4  # Same as counter = counter / 4
print(f"After counter /= 4: {counter}")

# Reset for demo
counter = 10
print(f"\nReset counter to: {counter}")

counter //= 3  # Floor division assignment
print(f"After counter //= 3: {counter}")

counter %= 4   # Modulus assignment
print(f"After counter %= 4: {counter}")

counter **= 2  # Exponentiation assignment
print(f"After counter **= 2: {counter}")

# Combined assignment with other types
text = "Hello"
text += " World"  # String concatenation assignment
print(f"\nString assignment: text = '{text}'")

numbers = [1, 2]
numbers += [3, 4]  # List concatenation assignment
print(f"List assignment: numbers = {numbers}")

# Operator Precedence Examples
print("\n3. Operator Precedence:")
result = 2 + 3 * 4
print(f"2 + 3 * 4 = {result} (multiplication before addition)")

result = (2 + 3) * 4
print(f"(2 + 3) * 4 = {result} (parentheses change precedence)")

result = 2 ** 3 + 1
print(f"2 ** 3 + 1 = {result} (exponentiation before addition)")

result = 2 ** (3 + 1)
print(f"2 ** (3 + 1) = {result} (parentheses change precedence)")

# Complex expression
expr = 10 + 5 * 2 ** 3 - 10 / 2
print(f"\nComplex expression: 10 + 5 * 2 ** 3 - 10 / 2 = {expr}")
print("Steps:")
print("  2 ** 3 = 8")
print("  5 * 8 = 40")
print("  10 / 2 = 5.0")
print("  10 + 40 - 5.0 = 45.0")

print("\nEnd of Arithmetic & Assignment Operators demonstration.")