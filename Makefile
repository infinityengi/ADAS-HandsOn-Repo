.PHONY: setup notebooks test lint demo

setup:
	@echo "Create conda env: conda env create -f environment.yml"

notebooks:
	@echo "Execute a small set of notebooks (example)"
	jupyter nbconvert --to notebook --execute notebooks/01_foundations/lecture-01-pid-demo.ipynb --output executed/lecture-01-pid-demo.ipynb

test:
	pytest -q

lint:
	@echo "Run linting / formatting tools (install black/flake8 if needed)."

demo:
	@echo "Demo target: run small script to create demos (not provided here)."
