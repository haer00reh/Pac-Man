
import sys
from importlib.util import find_spec
from typing import Callable


def main() -> None:
    """Run the application after validating command-line arguments.
    Returns:
        None
    """
    try:
        err: Callable = lambda n: f"no module named '{n}'"
        for m in ('pygame', "pydantic", "mazegenerator"):
            if not check_module(m):
                raise ModuleNotFoundError(err(m))

        from srcs.gui import GUI
        if len(sys.argv) != 2:
            print("Usage: uv run python3 pac-man.py <config.json>",
                  file=sys.stderr)
            sys.exit(1)
        gui: GUI = GUI()
        gui.render()
    except BaseException as e:
        print(f"{e.__class__.__name__}: {e}", file=sys.stderr)


def check_module(name: str) -> bool:
    """Check whether a Python module is available for import.

    Args:
        name (str): The name of the module to check.

    Returns:
        bool: True if the module can be found, False otherwise.
    """
    return bool(find_spec(name))


if __name__ == "__main__":
    main()
