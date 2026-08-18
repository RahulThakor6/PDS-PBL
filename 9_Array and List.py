# 9. Array / List
# This file demonstrates lists (Python's primary array-like structure) and list operations.

print("Lists (Arrays) in Python")
print("=" * 40)

# Creating lists
print("\n1. Creating Lists:")
empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4], [5, 6]]

print(f"empty_list: {empty_list}")
print(f"numbers: {numbers}")
print(f"mixed: {mixed}")
print(f"nested: {nested}")

# Using list() constructor
print(f"\nUsing list() constructor:")
print(f"list('hello'): {list('hello')}")
print(f"list(range(5)): {list(range(5))}")

# List indexing and slicing
print("\n2. List Indexing and Slicing:")
fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']
print(f"fruits = {fruits}")

print(f"\nIndexing:")
print(f"fruits[0] = '{fruits[0]}' (first item)")
print(f"fruits[2] = '{fruits[2]}' (third item)")
print(f"fruits[-1] = '{fruits[-1]}' (last item)")
print(f"fruits[-3] = '{fruits[-3]}' (third from last)")

print(f"\nSlicing:")
print(f"fruits[1:4] = {fruits[1:4]} (indexes 1,2,3)")
print(f"fruits[:3] = {fruits[:3]} (first three items)")
print(f"fruits[2:] = {fruits[2:]} (from index 2 to end)")
print(f"fruits[:] = {fruits[:]} (copy of entire list)")
print(f"fruits[::2] = {fruits[::2]} (every second item)")
print(f"fruits[::-1] = {fruits[::-1]} (reversed list)")

# Modifying lists
print("\n3. Modifying Lists:")
# Adding elements
print(f"Original fruits: {fruits}")
fruits.append('fig')
print(f"After append('fig'): {fruits}")

fruits.insert(1, 'avocado')  # Insert at index 1
print(f"After insert(1, 'avocado'): {fruits}")

# Extending with another list
more_fruits = ['grape', 'honeydew']
fruits.extend(more_fruits)
print(f"After extend(['grape', 'honeydew']): {fruits}")

# Removing elements
removed_item = fruits.pop()  # Remove and return last item
print(f"After pop(): removed '{removed_item}', list is now: {fruits}")

removed_item = fruits.pop(1)  # Remove and return item at index 1
print(f"After pop(1): removed '{removed_item}', list is now: {fruits}")

fruits.remove('cherry')  # Remove first occurrence of 'cherry'
print(f"After remove('cherry'): {fruits}")

# Clearing list
clear_list = [1, 2, 3, 4, 5]
print(f"\nBefore clear: {clear_list}")
clear_list.clear()
print(f"After clear(): {clear_list}")

# List methods and operations
print("\n4. List Methods and Operations:")
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"numbers = {numbers}")

print(f"len(numbers): {len(numbers)}")
print(f"max(numbers): {max(numbers)}")
print(f"min(numbers): {min(numbers)}")
print(f"sum(numbers): {sum(numbers)}")

print(f"numbers.index(4): {numbers.index(4)} (first occurrence of 4)")
print(f"numbers.count(1): {numbers.count(1)} (how many times 1 appears)")

# Sorting
print(f"\nOriginal numbers: {numbers}")
numbers.sort()
print(f"After sort(): {numbers}")

numbers.sort(reverse=True)
print(f"After sort(reverse=True): {numbers}")

# Using sorted() function (returns new list)
original = [5, 2, 8, 1, 9]
sorted_list = sorted(original)
print(f"\noriginal: {original}")
print(f"sorted(original): {sorted_list}")
print(f"original after sorted(): {original} (unchanged)")

# Reversing
print(f"\nReversing:")
nums = [1, 2, 3, 4, 5]
print(f"nums: {nums}")
nums.reverse()
print(f"After reverse(): {nums}")

# Copying lists
print(f"\n5. Copying Lists:")
original = [1, 2, 3]
copy1 = original.copy()  # Using copy() method
copy2 = list(original)   # Using list() constructor
copy3 = original[:]      # Using slicing

print(f"original: {original}")
print(f"copy1: {copy1}")
print(f"copy2: {copy2}")
print(f"copy3: {copy3}")

# Modifying copy to show it's independent
copy1.append(4)
print(f"\nAfter copy1.append(4):")
print(f"original: {original}")
print(f"copy1: {copy1}")

# List comprehensions
print("\n6. List Comprehensions:")
# Create a list of squares
squares = [x**2 for x in range(1, 6)]
print(f"Squares of 1-5: {squares}")

# Create a list of even numbers
evens = [x for x in range(1, 11) if x % 2 == 0]
print(f"Even numbers 1-10: {evens}")

# Create a list of uppercase strings
words = ['hello', 'world', 'python']
upper_words = [word.upper() for word in words]
print(f"Uppercase words: {upper_words}")

# Nested list comprehension (flattening)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(f"Matrix: {matrix}")
print(f"Flattened: {flattened}")

# Practical example: shopping cart
print("\n7. Practical Example - Shopping Cart:")
cart = [
    {"item": "Apple", "price": 0.5, "quantity": 4},
    {"item": "Banana", "price": 0.25, "quantity": 6},
    {"item": "Orange", "price": 0.75, "quantity": 3}
]

print("Shopping Cart:")
total = 0
for item in cart:
    item_total = item["price"] * item["quantity"]
    total += item_total
    print(f"{item['item']}: ${item['price']} × {item['quantity']} = ${item_total:.2f}")

print(f"Total: ${total:.2f}")

# Find most expensive item
most_expensive = max(cart, key=lambda x: x["price"])
print(f"Most expensive item: {most_expensive['item']} (${most_expensive['price']})")

# Calculate total quantity
total_quantity = sum(item["quantity"] for item in cart)
print(f"Total items: {total_quantity}")

print("\nEnd of Lists demonstration.")