import argparse


def main():
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("-V", "--version", action="version", version="hello 1.0.0")
    parser.add_argument("name", nargs="?", default="world")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
