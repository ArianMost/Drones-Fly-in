PYTHON = uv run python
MAIN = main.py
MAP ?= maps/easy/01_linear_path.txt

install:
	pip install -r requirements.txt

run:
	$(PYTHON) $(MAIN) $(if $(filter-out $@,$(MAKECMDGOALS)),$(filter-out $@,$(MAKECMDGOALS)),$(MAP))

debug:
	$(PYTHON) -m pdb $(MAIN) $(if $(filter-out $@,$(MAKECMDGOALS)),$(filter-out $@,$(MAKECMDGOALS)),$(MAP))

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf __pycache__
	rm -rf .mypy_cache
	rm -rf .pytest_cache
	rm -rf .venv

lint:
	$(PYTHON) -m flake8 --exclude=venv,.venv .
	$(PYTHON) -m mypy .

lint-strict:
	$(PYTHON) -m flake8 --exclude=venv,.venv .
	$(PYTHON) -m mypy --strict .

test:
	pytest

.PHONY: install run debug clean lint lint-strict test
