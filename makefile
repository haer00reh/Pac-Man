all:
	@clear
	@uv run python3 pac-man.py config.json
	@$(MAKE) clean
# 	clear

clean:
	@rm -rf srcs/__pycache* srcs/*/__pycache* .mypy_cache

fclean: clean
	@rm -rf .venv

install:
	uv sync

debug:
	uv run python3 -m pdb pac-man.py config.json


lint:
	flake8 pac-man.py srcs/*.py
	mypy . --warn-return-any \
	--warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs \
	--check-untyped-defs
