#!/usr/bin/env python3

import math
import sys

def calculate_area(radius):
    """Calculates the area of a circle using math.pi."""
    if radius < 0:
        print("Error: Radius cannot be negative.", file=sys.stderr)
        sys.exit(1)
    return math.pi * (radius ** 2)

if __name__ == "__main__":
    # Example usage
    r = 5
    area = calculate_area(r)
    print(f"The area of a circle with radius {r} is {area:.2f}")

    # Another example using math.sqrt
    number = 16
    square_root = math.sqrt(number)
    print(f"The square root of {number} is {square_root:.0f}")

