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

print('hello'[0:4:2])  # skip every second charcter


# cleaning

name = "    Hemant     "
name = name.strip()
# name = name.lstrip()
# name = name.rstrip()
name = "#####Hemant#####"
name = name.strip("#")
print(name)

search = " Email ".lower().strip()
data = "email  ".lower().strip()
print(search == data)

data = "968-Maria, ( D@t@ Engineer );; 27y  "

cleaned = data.replace("968-", "").replace("(", "").replace(")", "")
print(cleaned)

cleaned = cleaned.replace(",", " ").replace(";", " ")
cleaned = cleaned.replace("@", "a").replace("y", "").strip()
print(cleaned)

parts = cleaned.split()
print(cleaned)

name = parts[0].lower()
role = " ".join(parts[1:3]).lower()
age = parts[3]
print(f"name : {name} | role : {role} | age : {age}")
