#!/usr/bin/env python3

def main() -> None:
    cost = 50

    while cost > 0:
        print(f"Amount Due: {cost}")
        coin = int(input("Insert Coin: "))
        if coin == 25 or coin == 10 or coin == 5:
            cost -= coin
    print(f"Change Owed: {abs(cost)}")


if __name__ == "__main__":
    main()
