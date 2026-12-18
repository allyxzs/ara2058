.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara2058 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2058 demo
grafico:
	./bin/ara2058 grafico assets/grafico.svg
serve:
	./bin/ara2058 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2058 grafico /tmp/ara2058-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2058-grafico-check.svg
	./bin/ara2058 demo > /dev/null
	./bin/ara2058 plan exemplo/items.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
