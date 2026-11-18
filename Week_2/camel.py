#!/usr/bin/env python3

def main() -> None:
    name = input("camelCase: ")
    result = ""
    for i in name:
        if i.isupper():
            result += "_" + i.lower()
        else:
            result += i
    print(f"snake_case: {result}")


main()
