import ast
import math


def ast_to_byte(node: ast.stmt) -> int:
    if isinstance(node, ast.FunctionDef):
        return math.prod(ast_to_byte(child) for child in node.body)
    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
        value = node.value.value
        if isinstance(value, int):
            return value
    return -1
