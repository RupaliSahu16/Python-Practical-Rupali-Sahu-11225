import math


class NegativeSqrtError(Exception):
    pass


history = []


def calculate(choice, a, b=0):

    if choice == "1":
        return a + b

    elif choice == "2":
        return a - b

    elif choice == "3":
        return a * b

    elif choice == "4":
        return a / b

    elif choice == "5":
        return a ** b

    elif choice == "6":
        if a < 0:
            raise NegativeSqrtError("Square root of negative number is not allowed.")
        return math.sqrt(a)

    elif choice == "7":
        if a <= 0:
            raise ValueError("Logarithm is defined only for positive numbers.")
        return math.log(a)

    elif choice == "8":
        return math.sin(math.radians(a))

    elif choice == "9":
        return math.cos(math.radians(a))

    elif choice == "10":
        return math.tan(math.radians(a))


while True:

    print("\n====== SCIENTIFIC CALCULATOR ======")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. View History")
    print("12. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "12":
        print("Calculator closed. Have a great day!")
        break

    if choice == "11":
        print("\n====== CALCULATION HISTORY ======")

        if len(history) == 0:
            print("No calculations yet. Let's change that!")
        else:
            for item in history:
                print(item)

        continue

    status = "Calculation not completed"

    try:

        if choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]:
            raise ValueError("Invalid menu choice!")

        a = float(input("Enter first number: "))

        if choice in ["1", "2", "3", "4", "5"]:
            b = float(input("Enter second number: "))
        else:
            b = 0

        if choice == "4" and b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")

        result = calculate(choice, a, b)

    except ValueError as e:
        print("Oops!", e)

    except ZeroDivisionError as e:
        print("Math error:", e)

    except NegativeSqrtError as e:
        print("Oops!", e)

    except OverflowError:
        print("The result is too large to calculate!")

    else:
        print("\nYay! Calculation successful!")
        print("Result:", result)

        history.append(str(a) + " Operation " + str(b) + " = " + str(result))
        status = "Success"

    finally:
        print("Calculation Status:", status)
        print("Thanks for using our calculator!")