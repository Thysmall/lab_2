"""
    Program Name: Lab 2 - String Manipulator
    Author: Jordan Betz
    Purpose: Reverse an input string and output it.
    Date: 1/22/2026
"""

print("Input a message and you will get it reversed back.")
initial: str = input("Input: ")
length: int = len(initial)
final: str = ""
for x in range(length-1, -1, -1):
    final = final + initial[x]
print(f"Initial input: {initial} \nOutput: {final}")
print(f"There are {length} characters in your message.")