install:
	pip install -r requirements.txt

run:
	jupyter notebook

test:
	python -m pytest tests/
