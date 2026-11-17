#!/usr/bin/env python3

def main() -> None:
    time = input("What time is it: ")
    result = convert(time)
    if 7.0 <= result <= 8.0:
        print("breakfast time")
    elif 12.0 <= result <= 13.0:
        print("lunch time")
    elif 18.0 <= result <= 19.0:
        print("dinner time")


def convert(time: str) -> float:
    if time.endswith("a.m.") or time.endswith("p.m."):
        hours, minute, period = time.replace(":", " ").split()
    else:
        hours, minute = time.split(":")
        period = None

    n_hours, n_minute = int(hours), int(minute)

    if period == "p.m." and n_hours != 12:
        n_hours += 12
    elif period == "a.m." and n_hours == 12:
        n_hours = 0

    return n_hours + (n_minute / 60)


if __name__ == "__main__":
    main()
