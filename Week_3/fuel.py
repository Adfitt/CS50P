#!/usr/bin/env python3

def main() -> None:

    percent = get_percent("Fraction: ")

    if percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")


def get_percent(prompt: str) -> int:
    while True:
        try:
            first = input(prompt)
            a, b = first.split("/")
            n, d = int(a), int(b)

            if n < 0 or d <= 0 or n > d:
                continue

            return round(n / d * 100)

        except (ValueError, ZeroDivisionError):
            pass


if __name__ == "__main__":
    main()
