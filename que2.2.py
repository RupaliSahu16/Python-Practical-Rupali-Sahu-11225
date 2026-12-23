operations = 0


def count_operation():
    global operations
    operations += 1


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def list_sum(nums):
    if len(nums) == 0:
        return 0
    return nums[0] + list_sum(nums[1:])


def binary_search(nums, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if nums[mid] == target:
        return mid
    elif nums[mid] > target:
        return binary_search(nums, target, low, mid - 1)
    else:
        return binary_search(nums, target, mid + 1, high)


def greet(name="Friend"):
    print("Heyy", name + "! Welcome aboard!")


def show_details(name, course):
    print("Name:", name)
    print("Course:", course)


def show_operations():
    print("Total operations performed:", operations)


while True:
    print("\n====== PYTHON TOOLKIT ======")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Function Arguments")
    print("6. Data Transformation")
    print("7. Show Total Operations")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Oops! Enter a positive number.")
            continue

        print("Fibonacci Series:")
        for i in range(n):
            print(fibonacci(i), end=" ")

        print("\nNice! Fibonacci magic completed!")
        count_operation()

    elif choice == "2":
        n = int(input("Enter a number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers.")
            continue

        print("Factorial:", factorial(n))
        print("There you go! Calculation completed.")
        count_operation()

    elif choice == "3":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

        print("Your list:", nums)
        print("Sum:", list_sum(nums))
        print("All added up! Easy peasy.")
        count_operation()

    elif choice == "4":
        nums = sorted(list(map(int, input("Enter numbers separated by spaces: ").split())))
        target = int(input("Enter number to search: "))

        result = binary_search(nums, target, 0, len(nums) - 1)

        if result == -1:
            print("Oops! Number not found.")
        else:
            print("Found at index:", result)
            print("Yay! We found it!")

        count_operation()

    elif choice == "5":
        greet()
        greet("Alex")

        show_details(name="Alex", course="Python Programming")

        local_var = "I am a local variable"
        print(local_var)

        show_operations()
        count_operation()

    elif choice == "6":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

        clean = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, clean))
        discounted = list(map(lambda x: x * 0.9, evens))
        squared = list(map(lambda x: x ** 2, evens))

        print("\nOriginal List:", nums)
        print("After removing negatives:", clean)
        print("Even Numbers:", evens)
        print("After 10% Discount:", discounted)
        print("Squared Values:", squared)

        print("Data transformation complete! Looking good!")
        count_operation()

    elif choice == "7":
        show_operations()

    elif choice == "8":
        print("That's a wrap! See you again!")
        break

    else:
        print("Oops! Invalid choice. Try again!")