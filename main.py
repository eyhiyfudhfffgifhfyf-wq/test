#!/usr/bin/env python3
"""A small command-line calculator using Python's Decimal type."""

import argparse
import sys
from decimal import Decimal, InvalidOperation


def parse_number(value: str) -> Decimal:
    """Parse a command-line value as a decimal number."""
    try:
        return Decimal(value)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError(f"not a valid number: {value}") from exc


def calculate(operation: str, left: Decimal, right: Decimal) -> Decimal:
    """Calculate the result for one of the supported operations."""
    if operation == "add":
        return left + right
    if operation == "subtract":
        return left - right
    if operation == "multiply":
        return left * right
    if operation == "divide":
        if right == 0:
            raise ZeroDivisionError("cannot divide by zero")
        return left / right
    raise ValueError(f"unsupported operation: {operation}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Perform precise basic arithmetic from the command line."
    )
    parser.add_argument(
        "operation",
        choices=("add", "subtract", "multiply", "divide"),
        help="arithmetic operation",
    )
    parser.add_argument("left", type=parse_number, help="first number")
    parser.add_argument("right", type=parse_number, help="second number")
    args = parser.parse_args()

    try:
        result = calculate(args.operation, args.left, args.right)
    except ZeroDivisionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(format(result, "f"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
