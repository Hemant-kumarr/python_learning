# ==========================================
# PYTHON BUILT-IN DATA TYPES - FULL EXAMPLE
# ==========================================

# 1. NUMERIC TYPES
# ----------------
# int: Whole numbers, positive or negative, without decimals
age = 25
print(f"Value: {age} | Type: {type(age)}")

# float: Numbers with a decimal point
price = 19.99
print(f"Value: {price} | Type: {type(price)}")

# complex: Numbers with a real and imaginary part (written with 'j')
complex_num = 3 + 4j
print(f"Value: {complex_num} | Type: {type(complex_num)}")


# 2. TEXT TYPE
# ------------
# str (String): Sequence of characters enclosed in single or double quotes
greeting = "Hello, Python!"
print(f"Value: {greeting} | Type: {type(greeting)}")


# 3. BOOLEAN TYPE
# ---------------
# bool: Represents truth values (True or False)
is_active = True
print(f"Value: {is_active} | Type: {type(is_active)}")


# 4. SEQUENCE TYPES
# -----------------
# list: Ordered, mutable (changeable) collection; allows duplicate items
fruits = ["apple", "banana", "cherry", "apple"]
fruits.append("orange")  # Modifying the list
print(f"Value: {fruits} | Type: {type(fruits)}")

# tuple: Ordered, immutable (unchangeable) collection; allows duplicate items
coordinates = (10.5, 20.8)
print(f"Value: {coordinates} | Type: {type(coordinates)}")

# range: Represents an immutable sequence of numbers (commonly used in loops)
number_range = range(1, 6)  # Numbers from 1 to 5
print(f"Value: {list(number_range)} | Type: {type(number_range)}")


# 5. MAPPING TYPE
# ---------------
# dict (Dictionary): Unordered (ordered in Python 3.7+), mutable collection of key:value pairs
student = {
    "name": "Aarav",
    "age": 21,
    "course": "Computer Science"
}
print(f"Value: {student} | Type: {type(student)}")


# 6. SET TYPES
# ------------
# set: Unordered, mutable collection of unique items (automatically removes duplicates)
unique_numbers = {1, 2, 3, 3, 4}
print(f"Value: {unique_numbers} | Type: {type(unique_numbers)}")

# frozenset: Immutable version of a set (cannot add or remove items after creation)
frozen_vowels = frozenset(["a", "e", "i", "o", "u"])
print(f"Value: {frozen_vowels} | Type: {type(frozen_vowels)}")


# 7. BINARY TYPES
# ---------------
# bytes: Immutable sequence of bytes (integers between 0 and 255)
byte_data = b"Hello"
print(f"Value: {byte_data} | Type: {type(byte_data)}")

# bytearray: Mutable sequence of bytes
mutable_bytes = bytearray(5)  # Creates 5 null bytes
print(f"Value: {mutable_bytes} | Type: {type(mutable_bytes)}")

# memoryview: Allows direct access to the internal memory of an object without copying
mem_view = memoryview(bytes(5))
print(f"Value: {mem_view} | Type: {type(mem_view)}")


# 8. NONE TYPE
# ------------
# NoneType: Represents the absence of a value or a null value
empty_value = None
print(f"Value: {empty_value} | Type: {type(empty_value)}")


print("-----------------------")
name = "hemant suthar"
age = 21
height = 5.5
student = True
no = None

print("Name : ", name)
print("Age : ", age)
print("Height : ", height)
print("Student : ", student)
print("Any vlaue :", no)
