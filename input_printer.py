#!/usr/bin/env python3
"""
Simple script that reads a line from standard input and prints it.
"""

def main():
    try:
        user_input = input("Enter something: ")
        print(user_input)
    except EOFError:
        # No input provided
        pass

if __name__ == "__main__":
    main()
