# Buggy Code

print("Buggy Code Output:")

numbers = [1, 2, 3, 4, 5]

try:
    for i in range(len(numbers)):
        numbers.remove(numbers[i])

    print(numbers)

except Exception as e:
    print("Error Occurred:", e)

# Explanation of the Bug

"""
Why does the bug occur?

When elements are removed from a list during iteration,
the size of the list changes dynamically.

However, range(len(numbers)) is calculated only once
at the beginning of the loop.

As elements are removed:
- indexes shift
- some elements are skipped
- eventually an IndexError may occur

Example:
Original List: [1, 2, 3, 4, 5]

After removing 1:
[2, 3, 4, 5]

Now indexes shift left,
but loop continues with next index,
causing incorrect behavior.
"""

# Correct Solution

print("\nCorrect Solution Output:")

numbers = [1, 2, 3, 4, 5]

# Using clear() to safely remove all elements
numbers.clear()

print(numbers)

# Time Complexity

"""
Time Complexity Analysis:

Buggy Approach:
- remove() operation takes O(n)
- repeated n times
- Overall Complexity = O(n²)

Correct Approach using clear():
- clear() removes all elements efficiently
- Time Complexity = O(1)

Therefore, clear() is the better and optimized solution.
"""