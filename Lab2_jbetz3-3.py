"""
    Program Name: Lab 2 - String Manipulator
    Author: Jordan Betz
    Purpose: Reverse an input string.
    Date: 1/22/2026
"""

print("Input a message and you will get it reversed back.")
initial: str = input("Input: ")
length: int = len(initial)
looper: int = length
final: str = ""
while looper > 0:
    final = final + initial[looper -1]
    looper -= 1
print(f"Initial input: {initial} \nOutput: {final}")
print(f"There are {length} characters in your message")