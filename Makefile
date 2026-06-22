install:
	poetry install

env:
	poetry run python -c "from pathlib import Path; Path('src/.env').write_text(Path('src/.env.example').read_text(encoding='utf-8'), encoding='utf-8')"

lint:
	poetry run ruff format src
	poetry run ruff check src --fix
	poetry run mypy src

test:
	poetry run pytest

run:
	poetry run python src/main.py
