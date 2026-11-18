#!/usr/bin/env python3

def main() -> None:
    original = input("input: ")
    result = ""
    for c in original:
        if c.lower() not in "aeiou":
            result += c
    print(f"Output: {result}")


if __name__ == "__main__":
    main()
