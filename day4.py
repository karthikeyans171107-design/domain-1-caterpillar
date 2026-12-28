
# ==========================================
# WEEK 1 - DAY 4
# LOGIC BUILDING WITH PYTHON
# ==========================================


# PROGRAM 1: EVEN OR ODD

print("\n--- PROGRAM 1: EVEN OR ODD ---")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# PROGRAM 2: LARGEST OF THREE NUMBERS

print("\n--- PROGRAM 2: LARGEST NUMBER ---")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# PROGRAM 3: STUDENT GRADE CALCULATION

print("\n--- PROGRAM 3: STUDENT GRADE ---")

mark = float(input("Enter your mark: "))

if mark < 0 or mark > 100:
    print("Invalid Mark")
elif mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
elif mark >= 60:
    print("Grade D")
else:
    print("Fail")


# PROGRAM 4: SUM OF EVEN AND ODD NUMBERS

print("\n--- PROGRAM 4: EVEN AND ODD SUM ---")

n = int(input("Enter a number: "))

even_sum = 0
odd_sum = 0

for i in range(1, n + 1):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print("Even Sum:", even_sum)
print("Odd Sum:", odd_sum)


# PROGRAM 5: PRIME NUMBER CHECKING

print("\n--- PROGRAM 5: PRIME NUMBER ---")

num = int(input("Enter a number: "))

if num <= 1:
    print("Not a Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print("Not a Prime Number")
            break
    else:
        print("Prime Number")


# ==========================================
# END OF DAY 4
# ==========================================

print("\nDAY 4 COMPLETED SUCCESSFULLY!")
