import argparse


def main():
    parser = argparse.ArgumentParser(description="Generate Fibonacci numbers up to a limit")
    parser.add_argument("limit", type=int, help="Upper limit for Fibonacci numbers")
    args = parser.parse_args()

    from fibonacci import fibonacci_up_to
    for num in fibonacci_up_to(args.limit):
        print(num)


if __name__ == "__main__":
    main()
