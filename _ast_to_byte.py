import ast
import math


def ast_to_byte(node: ast.stmt) -> int:
    if isinstance(node, ast.FunctionDef):
        return math.prod(ast_to_byte(child) for child in node.body)
    if isinstance(node, ast.For) and isinstance(node.iter, ast.Call):
        count = node.iter.args[0]
        if isinstance(count, ast.Constant) and isinstance(count.value, int):
            return ast_to_byte(node.body[0]) ** count.value
    if isinstance(node, ast.With):
        return 5
    if isinstance(node, ast.If):
        if not node.orelse:
            return 7
        if len(node.orelse) == 1 and isinstance(node.orelse[0], ast.If):
            return 11
        return 13
    if isinstance(node, ast.Try):
        handler_type = node.handlers[0].type
        if isinstance(handler_type, ast.Name) and handler_type.id == "ModuleNotFoundError":
            return 19
        return 17
    if isinstance(node, ast.While):
        return 29 if node.orelse else 23
    if isinstance(node, ast.Match):
        return 31
    if isinstance(node, ast.Assign):
        value = node.value
        if isinstance(value, ast.ListComp):
            return 2
        if isinstance(value, ast.DictComp):
            return 3
        if isinstance(value, ast.SetComp):
            return 37
        if isinstance(value, ast.Lambda):
            return 41
        if isinstance(value, ast.JoinedStr):
            return 43
        if isinstance(value, ast.TemplateStr):
            return 47
        if isinstance(value, ast.Set):
            return 59
        if isinstance(value, ast.Compare):
            return 61
        if isinstance(value, ast.Constant) and isinstance(value.value, str):
            return 53
        if isinstance(value, ast.Constant) and isinstance(value.value, int):
            return value.value
    return -1
