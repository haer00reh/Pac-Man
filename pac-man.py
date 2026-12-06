from srcs.gui import GUI
import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python main.py <config.json>", file=sys.stderr)
        sys.exit(1)
    GUI()


if __name__ == "__main__":
    main()
