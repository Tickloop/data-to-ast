import ast
from argparse import ArgumentParser
from collections.abc import Callable
from pathlib import Path
from _byte_to_ast import bytes_to_ast
from _ast_to_byte import ast_to_byte


def compile(data: bytes) -> list[list[ast.stmt]]:
    chunk_size = 1024
    chunks = []
    for start in range(0, max(len(data), 1), chunk_size):
        chunk = []
        lineno = 1
        for idx in range(start, min(start + chunk_size, len(data))):
            temp_ast_node, lineno = bytes_to_ast(data[idx], idx, lineno)
            chunk.append(temp_ast_node)
        chunks.append(chunk)
    return chunks


def decompile(chunks: list[list[ast.stmt]]) -> bytes:
    return bytes(ast_to_byte(node) for chunk in chunks for node in chunk)


def list_chunk_paths(directory: Path) -> list[Path]:
    paths = [path for path in directory.glob("_*.py") if path.stem[1:].isdigit()]
    return sorted(paths, key=lambda path: int(path.stem[1:]))


def compile_file(input_path: str, output_dir: str) -> None:
    data = Path(input_path).read_bytes()
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    for path in list_chunk_paths(directory):
        path.unlink()
    for number, chunk in enumerate(compile(data), start=1):
        program = ast.unparse(ast.Module(body=chunk, type_ignores=[]))
        (directory / f"_{number:08}.py").write_text(program)


def decompile_file(input_dir: str, output_path: str) -> None:
    chunks = [
        ast.parse(path.read_text()).body for path in list_chunk_paths(Path(input_dir))
    ]
    Path(output_path).write_bytes(decompile(chunks))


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
