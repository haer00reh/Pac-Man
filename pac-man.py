import sys
from srcs.gui import GUI


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python main.py <config.json>", file=sys.stderr)
        sys.exit(1)
    try:
        GUI()
    except BaseException as e:
        print(f"{e.__class__.__name__}: {e}")


if __name__ == "__main__":
    main()
