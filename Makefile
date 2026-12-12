fetch:
	python fetch.py
demo:
	python run.py
test:
	python -m pytest -q
integration:
	INTEGRATION=1 python -m pytest -q
