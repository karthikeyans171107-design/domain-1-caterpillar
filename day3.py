# ==========================================
# WEEK 1 - DAY 3
# PYTHON FUNDAMENTALS
# Topics: Variables, Data Types, Input/Output
# ==========================================


# PROGRAM 1: VARIABLES

print("\n--- PROGRAM 1: VARIABLES ---")

name = "Karthi"
age = 20
mark = 95.5

print("Name:", name)
print("Age:", age)
print("Mark:", mark)


# PROGRAM 2: DATA TYPES

print("\n--- PROGRAM 2: DATA TYPES ---")

a = 10
b = 10.5
c = "Python"
d = True

print("Integer:", type(a))
print("Float:", type(b))
print("String:", type(c))
print("Boolean:", type(d))


# PROGRAM 3: USER INPUT

print("\n--- PROGRAM 3: USER INPUT ---")

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Name:", name)
print("Age:", age)


# PROGRAM 4: TYPE CONVERSION

print("\n--- PROGRAM 4: TYPE CONVERSION ---")

a = input("Enter first number: ")
b = input("Enter second number: ")

a = int(a)
b = int(b)

print("Addition:", a + b)


# PROGRAM 5: ARITHMETIC OPERATIONS

print("\n--- PROGRAM 5: ARITHMETIC OPERATIONS ---")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
    print("Floor Division:", a // b)
    print("Modulus:", a % b)
else:
    print("Division by zero is not possible.")


# PROGRAM 6: OUTPUT FORMATTING

print("\n--- PROGRAM 6: OUTPUT FORMATTING ---")

name = input("Enter your name: ")
mark = float(input("Enter your mark: "))

print(f"Hello {name}!")
print(f"Your mark is {mark:.2f}")


# PROGRAM 7: MULTIPLE INPUTS

print("\n--- PROGRAM 7: MULTIPLE INPUTS ---")

a, b, c = map(int, input("Enter three numbers: ").split())

print("First number:", a)
print("Second number:", b)
print("Third number:", c)
print("Total:", a + b + c)


# PROGRAM 8: SWAPPING TWO VARIABLES

print("\n--- PROGRAM 8: SWAPPING ---")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a, b = b, a

print("After swapping:")
print("A:", a)
print("B:", b)


# ==========================================
# END OF DAY 3
# ==========================================

print("\nDAY 3 COMPLETED SUCCESSFULLY!")