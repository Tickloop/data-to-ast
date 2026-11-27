import ast
from argparse import ArgumentParser
from collections.abc import Callable
from _byte_to_ast import bytes_to_ast
from _ast_to_byte import ast_to_byte


def compile(data: bytes) -> list[ast.stmt]:
    tree = []
    lineno = 1
    for idx, datum in enumerate(data):
        temp_ast_node, lineno = bytes_to_ast(datum, idx, lineno)
        tree.append(temp_ast_node)
    return tree


def decompile(nodes: list[ast.stmt]) -> bytes:
    data = []
    for idx, node in enumerate(nodes):
        temp_datum = ast_to_byte(node)
        data.append(temp_datum)
    return bytes(data)


def compile_file(input_path: str, output_path: str) -> None:
    with open(input_path, "rb") as f:
        data = f.read()
    program = ast.unparse(ast.Module(body=compile(data), type_ignores=[]))
    with open(output_path, "w") as f:
        f.write(program)


def decompile_file(input_path: str, output_path: str) -> None:
    with open(input_path, "r") as f:
        program = ast.parse(f.read())
    with open(output_path, "wb") as f:
        f.write(decompile(program.body))


def main() -> None:
    commands: dict[str, Callable[[str, str], None]] = {
        "compile": compile_file,
        "decompile": decompile_file,
    }
    parser = ArgumentParser()
    subparsers = parser.add_subparsers(required=True)
    for name, run in commands.items():
        command = subparsers.add_parser(name)
        command.add_argument("input_path")
        command.add_argument("output_path")
        command.set_defaults(run=run)
    args = parser.parse_args()
    args.run(args.input_path, args.output_path)


if __name__ == "__main__":
    main()
