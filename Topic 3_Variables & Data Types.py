# 3.Variables & Data Types
# This file demonstrates variables and data types in Python.

print("Variables & Data Types in Python")
print("=" * 40)

# 1. Numeric Types
print("1. Numeric Types:")
integer_var = 42
float_var = 3.14159
complex_var = 1 + 2j

print(f"Integer: {integer_var} (type: {type(integer_var)})")
print(f"Float: {float_var} (type: {type(float_var)})")
print(f"Complex: {complex_var} (type: {type(complex_var)})")

# 2. Text Type
print("\n2. Text Type (str):")
string_var = "Hello, Python!"
multiline_string = """This is a
multiline string."""
print(f"String: {string_var} (type: {type(string_var)})")
print(f"Multiline string:\n{multiline_string}")

# 3. Sequence Types
print("\n3. Sequence Types:")
# List
list_var = [1, 2, 3, "apple", "banana"]
print(f"List: {list_var} (type: {type(list_var)})")
print(f"List[0]: {list_var[0]}, List[-1]: {list_var[-1]}")

# Tuple
tuple_var = (10, 20, 30, "orange")
print(f"Tuple: {tuple_var} (type: {type(tuple_var)})")
print(f"Tuple[1]: {tuple_var[1]}")

# Range
range_var = range(5)
print(f"Range: {list(range_var)} (type: {type(range_var)})")

# 4. Mapping Type
print("\n4. Mapping Type (dict):")
dict_var = {"name": "Alice", "age": 25, "city": "New York"}
print(f"Dictionary: {dict_var} (type: {type(dict_var)})")
print(f"dict_var['name']: {dict_var['name']}")

# 5. Set Types
print("\n5. Set Types:")
set_var = {1, 2, 3, 4, 5}
print(f"Set: {set_var} (type: {type(set_var)})")
set_var.add(6)
print(f"After adding 6: {set_var}")

# 6. Boolean Type
print("\n6. Boolean Type:")
bool_true = True
bool_false = False
print(f"True: {bool_true} (type: {type(bool_true)})")
print(f"False: {bool_false} (type: {type(bool_false)})")

# 7. None Type
print("\n7. None Type:")
none_var = None
print(f"None: {none_var} (type: {type(none_var)})")

# 8. Variable Reassignment and Type Change
print("\n8. Variable Reassignment:")
var = 100
print(f"var = {var} (type: {type(var)})")
var = "Now I'm a string"
print(f"var = '{var}' (type: {type(var)})")
var = [1, 2, 3]
print(f"var = {var} (type: {type(var)})")

# 9. Type Conversion (Casting)
print("\n9. Type Conversion:")
num_str = "123"
num_int = int(num_str)
print(f"String '{num_str}' to int: {num_int} (type: {type(num_int)})")

num_float = float(num_str)
print(f"String '{num_str}' to float: {num_float} (type: {type(num_float)})")

int_num = 42
str_num = str(int_num)
print(f"Int {int_num} to string: '{str_num}' (type: {type(str_num)})")

# 10. Checking Types
print("\n10. Checking Types with isinstance():")
print(f"isinstance(42, int): {isinstance(42, int)}")
print(f"isinstance(3.14, float): {isinstance(3.14, float)}")
print(f"isinstance('hello', str): {isinstance('hello', str)}")
print(f"isinstance([1,2,3], list): {isinstance([1,2,3], list)}")
print(f"isinstance({'a':1}, dict): {isinstance({'a':1}, dict)}")

print("\nEnd of Variables & Data Types demonstration.")