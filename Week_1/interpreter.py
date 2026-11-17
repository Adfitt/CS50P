#!/usr/bin/env python3

def main() -> None:
    problem = input("Expression: ")
    x, y, z = problem.split(" ")
    num_x, num_z = float(x), float(z)
    match y:
        case "*":
            print(f"{num_x * num_z:.1f}")
        case "+":
            print(f"{num_x + num_z:.1f}")
        case "-":
            print(f"{num_x - num_z:.1f}")
        case "/":
            print(f"{num_x / num_z:.1f}")


main()
