"""
Problem 28: List Intersection (Find Common Elements)
Description: Find the common unique elements present in two separate lists.
"""

list1 = [2, 34, 54, 35, 44, 35]
list2 = [2, 46, 33, 99, 6, 35]
common_numbers = []

# Check each element of list1 against list2 and avoid duplicates in the result
for num in list1:
    if num in list2 and num not in common_numbers:
        common_numbers.append(num)

# Display the results
print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"Common Elements: {common_numbers}")
