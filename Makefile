.PHONY: install run lint format-check test ci clean

install:
	python -m pip install --upgrade pip
	pip install -r requirements-dev.txt
	pip install -e .

run:
	python -m hello_app

lint:
	ruff check .

format-check:
	black --check .

test:
	pytest --junitxml=test-results.xml

ci: lint format-check test run

clean:
	rm -rf .pytest_cache .ruff_cache test-results.xml
	find . -type d -name __pycache__ -exec rm -rf {} +
