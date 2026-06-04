# Python Programming Internship - Task 1
# Name: Geetha Lasya N

print("===== TASK 1 =====")

# 1. Sum of Two Numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum =", num1 + num2)

print("\n===== TASK 2 =====")

# 2. Odd or Even
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

print("\n===== TASK 3 =====")

# 3. Factorial
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial =", fact)

print("\n===== TASK 4 =====")

# 4. Fibonacci
n = int(input("Enter number of terms: "))
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print("\n\n===== TASK 5 =====")

# 5. Reverse String
text = input("Enter a string: ")
print("Reversed:", text[::-1])

print("\n===== TASK 6 =====")

# 6. Palindrome
word = input("Enter a word: ")
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

print("\n===== TASK 7 =====")

# 7. Leap Year
year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not Leap Year")

print("\n===== TASK 8 =====")

# 8. Armstrong Number
num = int(input("Enter a number: "))
order = len(str(num))
sum_val = sum(int(digit) ** order for digit in str(num))

if num == sum_val:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")