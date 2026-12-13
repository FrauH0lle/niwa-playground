import argparse


VERSION = "1.0.0"


def main():
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument(
        "-V", "--version", action="version", version=f"hello {VERSION}",
        help="print the program version and exit",
    )
    parser.add_argument("name", nargs="?", default="world")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
