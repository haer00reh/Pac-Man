all:
	@clear
	@uv run python3 pac-man.py config.json

run:
	@clear
	@uv run python3 pac-man.py config.json

clean:
	@rm -rf srcs/__pycache* srcs/*/__pycache* .mypy_cache build dist

fclean: clean
	@rm -rf .venv

install:
	uv sync

debug:
	uv run python3 -m pdb pac-man.py config.json

build:
	uv run pyinstaller --clean --noconfirm pacman.spec
	cp config.json dist/PacMan/config.json
	printf '%s\n' '#!/bin/sh' 'cd "$$(dirname "$$0")/_internal" || exit 1' 'exec ../PacMan ../config.json' > dist/PacMan/launcher.sh
	chmod +x dist/PacMan/launcher.sh
	cp INSTRUCTIONS.md dist/PacMan/

lint:
	flake8 . --exclude=.venv/
	mypy . --warn-return-any \
	--warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs \
	--check-untyped-defs

test:
	uv run python3 test.py

re: clean all
