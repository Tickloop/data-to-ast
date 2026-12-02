import ast
import math


def ast_to_byte(node: ast.stmt) -> int:
    if isinstance(node, ast.FunctionDef):
        return math.prod(ast_to_byte(child) for child in node.body)
    if isinstance(node, ast.For) and isinstance(node.iter, ast.Call):
        count = node.iter.args[0]
        if isinstance(count, ast.Constant) and isinstance(count.value, int):
            return ast_to_byte(node.body[0]) ** count.value
    if isinstance(node, ast.Assign):
        value = node.value
        if isinstance(value, ast.ListComp):
            return 2
        if isinstance(value, ast.DictComp):
            return 3
        if isinstance(value, ast.Constant) and isinstance(value.value, int):
            return value.value
    return -1
