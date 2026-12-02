compile:
	uv run --no-project python main.py compile ./bin/input.txt ./bin/output.py

decompile:
	uv run --no-project python main.py decompile ./bin/output.py ./bin/output.txt

verify:
	diff ./bin/input.txt ./bin/output.txt
