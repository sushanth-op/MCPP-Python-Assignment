# Q3: Main Program:
# Import the mymath module and call its functions based on the user's choice.

import mymath


while True:
    print("\n----- MYMATH MODULE PROGRAM -----")
    print("1. Find factorial")
    print("2. Check whether a number is prime")
    print("3. Reverse a number")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Program ended.")
        break

    if choice in ("1", "2", "3"):
        try:
            number = int(input("Enter an integer: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        if choice == "1":
            try:
                print("Factorial:", mymath.factorial(number))
            except ValueError as error:
                print(error)
        elif choice == "2":
            if mymath.is_prime(number):
                print(number, "is a prime number.")
            else:
                print(number, "is not a prime number.")
        elif choice == "3":
            print("Reversed number:", mymath.reverse_number(number))
    else:
        print("Invalid choice. Please select a number from 1 to 4.")
