# Kevin Bell
# 07 - Homework - Algorithm to Code
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework11.py
# This program calculates and prints the prime factorization of user-inputted
# positive integers until the user decides to stop.

# Import the math module for mathematical operations
import math

# Define a function to calculate and print the prime factorization of a number
def prime_factorization():
    # Continue asking for numbers until the user decides to stop
    while True:
        # Ask the user for a positive integer
        num = int(input("Please enter a positive integer for prime factorization: "))
        # If the number is less than 2, print an error message and ask for another number
        if num < 2:
            print("Error: The number must be greater than 1.")
            continue
        # Initialize k as the number entered by the user
        k = num
        # Initialize i as 2
        i = 2
        # Initialize an empty list to store the factors
        factors = []
        # Continue dividing the number by i while i*i is less than or equal to the number
        while i * i <= num:
            # If k is not divisible by i, increment i
            if k % i:
                i += 1
            else:
                # If k is divisible by i, divide k by i and add i to the list of factors
                k //= i
                factors.append(i)
        # If k is greater than 1 after the loop, add it to the list of factors
        if k > 1:
            factors.append(k)
        # Print the prime factorization of the number
        print(f"The prime factorization of {num} is:")
        print("\t", ", ".join(map(str, factors)))
        # Ask the user if they want to factorize another number
        answer = input(
            "Would you like to try another number (N for no, anything else is yes): ")
        # If the answer is 'n', break the loop and end the program
        if answer.lower() == 'n':
            break
    # Print a goodbye message
    print("Bye!!")

# If the script is run directly (not imported), call the prime_factorization function
if __name__ == "__main__":
    print("This program prints the prime factorization of positive integers")
    prime_factorization()