# Basic Calculator
# Read the user's name and two numbers.
name = input("Enter your name: ")
first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

# Display the greeting and arithmetic results.
print("Hello", name, sep=", ", end="!\n")
print("Sum =", first + second)
print("Difference =", first - second)
print("Product =", first * second)

# Avoid division by zero.
if second != 0:
    print("Division =", first / second)
    print("Integer division =", first // second)
    print("Remainder =", first % second)
else:
    print("Division, integer division and remainder are undefined.")

if first == 0 and second < 0:
    print("Power is undefined.")
else:
    print("Power =", first ** second)
