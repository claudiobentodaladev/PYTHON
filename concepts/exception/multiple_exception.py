try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("That was not an integer.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
except KeyboardInterrupt:
    print("\nKeyboard intorruption.")
