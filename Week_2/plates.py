#!/usr/bin/env python3

def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False

    number_found = False

    for c in s[2:]:
        if c.isdigit():
            if not number_found and c == "0":
                return False

            number_found = True

        elif number_found:
            return False

    return True


if __name__ == "__main__":
    main()
