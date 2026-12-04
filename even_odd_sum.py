#!/usr/bin/env python3
# Created by: Elohim
# Created on: Nov 2026
# This program calculates the sum of even and odd integers using loops and a try statement


def main():
    # Initial greeting
    print(
        "Welcome! This program reads a set of integers and calculates "
        "the sum of the even integers and the sum of the odd integers."
    )

    even_sum = 0
    odd_sum = 0

    # Input & validate how many integers the user wants to enter
    while True:
        count_string = input("How many integers do you want to enter? ")
        try:
            total_count = int(count_string)
            if total_count >= 0:
                break
            else:
                print("{} is not a positive integer. ".format(count_string), end="")
        except ValueError:
            print("{} is not an integer. ".format(count_string), end="")

    # Process: loop 'total_count' times to get each valid integer
    for counter in range(total_count):
        user_input = input("Enter an integer: ")

        # Keep asking until a valid integer is entered
        while True:
            try:
                number = int(user_input)
                break
            except ValueError:
                user_input = input(
                    "{} is not an integer. Enter an integer: ".format(user_input)
                )

        # Check if the integer is even or odd
        if number % 2 == 0:
            even_sum += number
        else:
            odd_sum += number

    # Output
    print("The sum of the even integers is: {}".format(even_sum))
    print("The sum of the odd integers is: {}".format(odd_sum))
    print("Done.")


if __name__ == "__main__":
    main()
