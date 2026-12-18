import random
import math
x = 5
y = 5.75
z = 2 + 3j

print(type(x))
print(type(y))
print(type(z))

x = "24"
y = 3.14
print(type(float(y)), y)
print(type(int(x)))

print(complex(2, 3))


# Rounding Numbers

price = 35.548745

print(round(price))
print(round(price, 2))
print(math.floor(price))
print(math.ceil(price))

print(math.trunc(price))


print(random.randint(1, 6))

x = 7.0
print(x.is_integer())

y = 7.4
print(y.is_integer())

print("Even") if (random.randint(1, 100) % 2) == 0 else print("Odd")
