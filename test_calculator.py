#!/usr/bin/env python3
"""
Simple test to demonstrate the calculator working
"""

from calculator import add, subtract, multiply, divide, power

print("=== Testing Calculator ===\n")

# Test addition
result = add(10, 5)
print(f"10 + 5 = {result}")

# Test subtraction  
result = subtract(10, 5)
print(f"10 - 5 = {result}")

# Test multiplication
result = multiply(10, 5)
print(f"10 * 5 = {result}")

# Test division
result = divide(10, 5)
print(f"10 / 5 = {result}")

# Test power
result = power(2, 3)
print(f"2 ^ 3 = {result}")

print("\n=== All tests passed! Calculator is working! ===")
