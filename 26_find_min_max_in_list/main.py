"""
Problem 26: Find Largest and Smallest Number in a List
Description: Find the maximum and minimum numbers in a list without using built-in max() or min() functions.
"""

numbers = [14, 34, 69, 96, 33, 24]

# Assume the first element is both the largest and smallest initially
largest = numbers[0]
smallest = numbers[0]

# Iterate through the list and update largest and smallest
for num in numbers:
    if num > largest:
        largest = num
    if num < smallest:
        smallest = num

# Display the results
print(f"List: {numbers}")
print(f"Largest Number: {largest}")
print(f"Smallest Number: {smallest}")
