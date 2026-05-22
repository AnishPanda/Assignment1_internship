"""
Task 3 — Functions & Error Handling

Objective:
Create a function named safe_divide(a, b)
that safely performs division while handling:
1. Division by zero
2. Invalid inputs
3. Unexpected errors

Author: Your Name
"""

def safe_divide(a, b):
    """
    Safely divides two numbers.

    Parameters:
    a (int/float): Numerator
    b (int/float): Denominator

    Returns:
    float or str:
        Returns division result if successful,
        otherwise returns an appropriate error message.
    """

    try:
        # Convert inputs to float
        a = float(a)
        b = float(b)

        # Perform division
        result = a / b

        return result

    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

    except ValueError:
        return "Error: Invalid input. Please enter numeric values only."

    except Exception as e:
        return f"Unexpected Error: {e}"


print("Safe Division Program")


num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

output = safe_divide(num1, num2)

print("Result:", output)