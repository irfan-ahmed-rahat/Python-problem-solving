27_remove_duplicates_from_list

"""
Problem 27: Remove Duplicates from a List
Description: Remove all duplicate values from a list and create a new list with unique elements.
"""

numbers = [14, 34, 69, 96, 33, 24, 10, 69, 33]
unique_numbers = []

# Check each number and add it to unique_numbers if it is not already present
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

# Display the results
print(f"Original List: {numbers}")
print(f"Unique List: {unique_numbers}")
