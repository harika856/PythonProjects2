# 🧮 Simple Calculator

# Step 1: Take inputs
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Step 2: Display menu
print("Select operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Step 3: Get user choice
choice = input("Enter your choice (1/2/3/4): ")

# Step 4: Perform calculation
if choice == '1':
    print("Result:", num1 + num2)
elif choice == '2':
    print("Result:", num1 - num2)
elif choice == '3':
    print("Result:", num1 * num2)
elif choice == '4':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error! Division by zero is not allowed.")
else:
    print("Invalid input")