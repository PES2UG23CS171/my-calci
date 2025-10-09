"""
Command Line Interface for Calculator
Example: python -m src.cli add 5 3
"""

import sys
import click
from src.calculator import add, subtract, multiply, divide, power, square_root


@click.command()
@click.argument("operation")
@click.argument("num1", type=float)
@click.argument("num2", type=float, required=False)
def calculate(operation, num1, num2=None):
    """Simple calculator CLI."""
    try:
        if operation == "add":
            result = add(num1, num2)
        elif operation == "subtract":
            result = subtract(num1, num2)
        elif operation == "multiply":
            result = multiply(num1, num2)
        elif operation == "divide":
            result = divide(num1, num2)
        elif operation == "power":
            result = power(num1, num2)
        elif operation in ("sqrt", "square_root"):
            if num2 is not None:
                click.echo("Square root only needs one argument.")
                sys.exit(1)
            result = square_root(num1)
        else:
            click.echo(f"Unknown operation: {operation}")
            sys.exit(1)

        # Format result nicely
        if result == int(result):
            click.echo(int(result))
        else:
            click.echo(f"{result:.2f}")

    except ValueError as err:
        click.echo(f"Error: {err}")
        sys.exit(1)
    except (TypeError, ArithmeticError) as err:
        # More specific than bare Exception
        click.echo(f"Error: {err}")
        sys.exit(1)
    except Exception as err:  # pylint: disable=broad-exception-caught
        # Keep a catch-all for safety, but mark acceptable
        click.echo(f"Unexpected error: {err}")
        sys.exit(1)


if __name__ == "__main__":  # pylint: disable=no-value-for-parameter
    calculate()  # pylint: disable=no-value-for-parameter
