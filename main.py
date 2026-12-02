import ast
import os
from argparse import ArgumentParser
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from _byte_to_ast import bytes_to_ast
from _ast_to_byte import ast_to_byte


def compile_chunk(data: bytes, start: int) -> str:
    body = []
    lineno = 1
    for offset, datum in enumerate(data):
        node, lineno = bytes_to_ast(datum, start + offset, lineno)
        body.append(node)
    return ast.unparse(ast.Module(body=body, type_ignores=[]))


def write_compiled_chunk(data: bytes, start: int, path: Path) -> None:
    path.write_text(compile_chunk(data, start))


def decompile_chunk(path: Path) -> bytes:
    return bytes(ast_to_byte(node) for node in ast.parse(path.read_text()).body)


def list_chunk_paths(directory: Path) -> list[Path]:
    paths = [path for path in directory.glob("_*.py") if path.stem[1:].isdigit()]
    return sorted(paths, key=lambda path: int(path.stem[1:]))


def create_pool() -> ProcessPoolExecutor:
    return ProcessPoolExecutor(max_workers=os.cpu_count())


def compile_file(input_path: str, output_dir: str) -> None:
    chunk_size = 1024
    data = Path(input_path).read_bytes()
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    for path in list_chunk_paths(directory):
        path.unlink()
    starts = range(0, max(len(data), 1), chunk_size)
    chunks = [data[start : start + chunk_size] for start in starts]
    paths = [directory / f"_{number:08}.py" for number in range(1, len(starts) + 1)]
    with create_pool() as pool:
        list(pool.map(write_compiled_chunk, chunks, starts, paths))


def decompile_file(input_dir: str, output_path: str) -> None:
    with create_pool() as pool:
        chunks = pool.map(decompile_chunk, list_chunk_paths(Path(input_dir)))
        Path(output_path).write_bytes(b"".join(chunks))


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
