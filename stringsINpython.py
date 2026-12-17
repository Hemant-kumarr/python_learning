# Types
name = "Hemant"
print(type(name))
age = 21

print("Youe Age is : " + str(age))

# Math

password = "123a"

print(len(password))

if len(password) < 8:
    print("Your password is to short!")
else:
    print("Good")

text = """
Python is easy to learn.
Python is powerful.
Many people love python.
"""

print(text.count("Python"))

date = "08/07/2026"
date = date.replace("/", "-")
print(date)
phone = "+49 (176) 123-4567"

print(phone.replace(" ", "").replace(
    "+", "").replace(")", "").replace("(", "").replace("-", ""))

first_name = "Hemant"
last_name = "Suthar"
full_name = first_name + " " + last_name
print(full_name)

name = "Hemant"
age = 21

print(f"My name is {name}. I am {age} year old.")

var = "adam-24-usa"

print(var.split("-"))

print("ha"*4)

print("cat"[0])
print('cat'[0:3])
print('cat'[-1])
print('cat'[-3:-1])

print('hello'[0:4:1])
