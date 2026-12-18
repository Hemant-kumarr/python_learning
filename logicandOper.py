email = ""
phone = ""
username = ""

# Allows registration
# if any field is filled

print(any([email, phone, username]))

# Allows registration
# if all field is filled

email = "dfgh"
phone = "23456"
username = "hemant.sutharr"

print(all([email, phone, username]))

print(isinstance("123", int))
print("Hello".endswith("o"))
print("Hello".startswith("o"))

# Is age between 18 and 30 ?

age = 20

print(18 <= age <= 30)


# check if the system is under presuure
cpu_usage = 70
memory_usage = 50

print(cpu_usage > 90 or memory_usage > 90)

# Checking user credentials before login

email = True
password = False

print(not (email and password))


# Allow access only if ther user is logged in
# or they are a guest
# but they must not be banned

is_logged_in = True
is_guest = False
is_banned = False

print((is_logged_in or is_guest) and not is_banned)

# Q1.
name = ""
age = 20

print(name != "" and age >= 18)

# Q2.

passwor = "Hemant@2005"

print(len(passwor) >= 8 and not (" " in passwor))

# Q3.

email = "hemant@.com"

print(email != "" and ("@" in email and "email".endswith(".com")))
