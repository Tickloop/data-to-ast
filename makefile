compile:
	uv run --no-project python main.py compile ./bin/input ./bin/compiled

decompile:
	uv run --no-project python main.py decompile ./bin/compiled ./bin/output

verify: compile decompile
	diff ./bin/input ./bin/output

