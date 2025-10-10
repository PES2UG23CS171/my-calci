"""
Calculator Module
Provides basic arithmetic functions with input validation.
"""


def add(a, b):
    """Return the sum of two numbers."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be numbers")
    return a * b


def divide(a, b):
    """Return the division of two numbers."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Division requires numeric inputs")
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# def power(a, b):
#     """Return a raised to the power of b."""
#     if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
#         raise TypeError("Both arguments must be numbers")
#     return a ** b


# def square_root(a):
#     """Return the square root of a number."""
#     if not isinstance(a, (int, float)):
#         raise TypeError("Square root requires a numeric input")
#     if a < 0:
#         raise ValueError("Cannot calculate square root of a negative number")
#     return a ** 0.5
