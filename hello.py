def calculator(choice , a , b):
    if choice == 1:
        print("Answer =", a + b)
    elif choice == 2:
        print("Answer =", a - b)
    elif choice == 3:
        print("Answer =", a * b)
    elif choice == 4:
       if b !=0:
        print("Answer =", a / b)
       else:
          print("Division by zero is not possibile!")
    else:
       print("Invalid choice")

print(" 🤖 Welcome to calculator 🤖 ")
print()

print("1. Addition")
print("2. subtraction")
print("3. Multiplication")
print("4. Division")
print()

choice = int(input("Enter your choice :"))
print()

a = int(input("Enter first number :"))
b = int(input("Enter second number :"))
print()

calculator(choice , a , b)
print()

print(" ❤️  Thank you for using this calculator ❤️ !!")
