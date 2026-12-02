import ast
import random
import sys
from collections.abc import Callable


def _create_prime_power(idx: int, lineno: int, prime: int, count: int) -> ast.stmt:
    if count == 1:
        return _byte_to_ast[prime](idx, lineno)
    body = _byte_to_ast[prime](idx, lineno + 1)
    return ast.For(
        target=ast.Name(id="x", ctx=ast.Store()),
        iter=ast.Call(
            func=ast.Name(id="range", ctx=ast.Load()),
            args=[ast.Constant(value=count)],
            keywords=[],
        ),
        body=[body],
        orelse=[],
        lineno=lineno,
        end_lineno=body.end_lineno or body.lineno,
    )


def _create_function_def(
    idx: int, lineno: int, prime_counts: dict[int, int]
) -> ast.stmt:
    body: list[ast.stmt] = []
    body_lineno = lineno + 1
    for prime, count in prime_counts.items():
        node = _create_prime_power(idx, body_lineno, prime, count)
        body.append(node)
        body_lineno = (node.end_lineno or node.lineno) + 1
    return ast.FunctionDef(
        name=f"_{idx}",
        args=ast.arguments(
            posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]
        ),
        body=body,
        decorator_list=[],
        lineno=lineno,
        end_lineno=body_lineno - 1,
    )


def _bytenode_0(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=0),
        lineno=lineno,
    )


def _bytenode_1(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=1),
        lineno=lineno,
    )


def _bytenode_2(idx: int, lineno: int) -> ast.stmt:
    start, stop = sorted(random.randint(0, sys.maxunicode) for _ in range(2))
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.ListComp(
            elt=ast.Call(
                func=ast.Name(id="chr", ctx=ast.Load()),
                args=[ast.Name(id="x", ctx=ast.Load())],
                keywords=[],
            ),
            generators=[
                ast.comprehension(
                    target=ast.Name(id="x", ctx=ast.Store()),
                    iter=ast.Call(
                        func=ast.Name(id="range", ctx=ast.Load()),
                        args=[ast.Constant(value=start), ast.Constant(value=stop)],
                        keywords=[],
                    ),
                    ifs=[],
                    is_async=0,
                )
            ],
        ),
        lineno=lineno,
    )


def _bytenode_3(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.DictComp(
            key=ast.Name(id="x", ctx=ast.Load()),
            value=ast.Call(
                func=ast.Name(id="chr", ctx=ast.Load()),
                args=[ast.Name(id="x", ctx=ast.Load())],
                keywords=[],
            ),
            generators=[
                ast.comprehension(
                    target=ast.Name(id="x", ctx=ast.Store()),
                    iter=ast.Call(
                        func=ast.Name(id="range", ctx=ast.Load()),
                        args=[ast.Constant(value=65), ast.Constant(value=91)],
                        keywords=[],
                    ),
                    ifs=[],
                    is_async=0,
                )
            ],
        ),
        lineno=lineno,
    )


def _bytenode_4(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2})


def _bytenode_5(idx: int, lineno: int) -> ast.stmt:
    return ast.With(
        items=[
            ast.withitem(
                context_expr=ast.Call(
                    func=ast.Name(id="open", ctx=ast.Load()),
                    args=[ast.Name(id="__file__", ctx=ast.Load())],
                    keywords=[],
                ),
                optional_vars=ast.Name(id="f", ctx=ast.Store()),
            )
        ],
        body=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Call(
                    func=ast.Attribute(
                        value=ast.Name(id="f", ctx=ast.Load()),
                        attr="read",
                        ctx=ast.Load(),
                    ),
                    args=[],
                    keywords=[],
                ),
                lineno=lineno + 1,
            )
        ],
        lineno=lineno,
        end_lineno=lineno + 1,
    )


def _bytenode_6(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1})


def _bytenode_7(idx: int, lineno: int) -> ast.stmt:
    left, right = (random.randint(0, 255) for _ in range(2))
    return ast.If(
        test=ast.Compare(
            left=ast.Constant(value=left),
            ops=[ast.Lt()],
            comparators=[ast.Constant(value=right)],
        ),
        body=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 1,
            )
        ],
        orelse=[],
        lineno=lineno,
        end_lineno=lineno + 1,
    )


def _bytenode_8(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3})


def _bytenode_9(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2})


def _bytenode_10(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1})


def _bytenode_11(idx: int, lineno: int) -> ast.stmt:
    if_left, if_right, elif_left, elif_right = (
        random.randint(0, 255) for _ in range(4)
    )
    return ast.If(
        test=ast.Compare(
            left=ast.Constant(value=if_left),
            ops=[ast.Lt()],
            comparators=[ast.Constant(value=if_right)],
        ),
        body=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 1,
            )
        ],
        orelse=[
            ast.If(
                test=ast.Compare(
                    left=ast.Constant(value=elif_left),
                    ops=[ast.Lt()],
                    comparators=[ast.Constant(value=elif_right)],
                ),
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 3,
                    )
                ],
                orelse=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 5,
                    )
                ],
                lineno=lineno + 2,
                end_lineno=lineno + 5,
            )
        ],
        lineno=lineno,
        end_lineno=lineno + 5,
    )


def _bytenode_12(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1})


def _bytenode_13(idx: int, lineno: int) -> ast.stmt:
    left, right = (random.randint(0, 255) for _ in range(2))
    return ast.If(
        test=ast.Compare(
            left=ast.Constant(value=left),
            ops=[ast.Lt()],
            comparators=[ast.Constant(value=right)],
        ),
        body=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 1,
            )
        ],
        orelse=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 3,
            )
        ],
        lineno=lineno,
        end_lineno=lineno + 3,
    )


def _bytenode_14(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 7: 1})


def _bytenode_15(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 5: 1})


def _bytenode_16(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4})


def _bytenode_17(idx: int, lineno: int) -> ast.stmt:
    return ast.Try(
        body=[
            ast.With(
                items=[
                    ast.withitem(
                        context_expr=ast.Call(
                            func=ast.Name(id="open", ctx=ast.Load()),
                            args=[ast.Constant(value=f"{idx}.txt")],
                            keywords=[],
                        ),
                        optional_vars=ast.Name(id="f", ctx=ast.Store()),
                    )
                ],
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Call(
                            func=ast.Attribute(
                                value=ast.Name(id="f", ctx=ast.Load()),
                                attr="read",
                                ctx=ast.Load(),
                            ),
                            args=[],
                            keywords=[],
                        ),
                        lineno=lineno + 2,
                    )
                ],
                lineno=lineno + 1,
                end_lineno=lineno + 2,
            )
        ],
        handlers=[
            ast.ExceptHandler(
                type=ast.Name(id="FileNotFoundError", ctx=ast.Load()),
                name=None,
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 4,
                    )
                ],
                lineno=lineno + 3,
            )
        ],
        orelse=[],
        finalbody=[],
        lineno=lineno,
        end_lineno=lineno + 4,
    )


def _bytenode_18(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 2})


def _bytenode_19(idx: int, lineno: int) -> ast.stmt:
    return ast.Try(
        body=[ast.Import(names=[ast.alias(name=f"module_{idx}")], lineno=lineno + 1)],
        handlers=[
            ast.ExceptHandler(
                type=ast.Name(id="ModuleNotFoundError", ctx=ast.Load()),
                name=None,
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 3,
                    )
                ],
                lineno=lineno + 2,
            )
        ],
        orelse=[],
        finalbody=[],
        lineno=lineno,
        end_lineno=lineno + 3,
    )


def _bytenode_20(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 5: 1})


def _bytenode_21(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 7: 1})


def _bytenode_22(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 11: 1})


def _bytenode_23(idx: int, lineno: int) -> ast.stmt:
    return ast.While(
        test=ast.Constant(value=True),
        body=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 1,
            ),
            ast.Break(lineno=lineno + 2),
        ],
        orelse=[],
        lineno=lineno,
        end_lineno=lineno + 2,
    )


def _bytenode_24(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 3: 1})


def _bytenode_25(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 2})


def _bytenode_26(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 13: 1})


def _bytenode_27(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 3})


def _bytenode_28(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 7: 1})


def _bytenode_29(idx: int, lineno: int) -> ast.stmt:
    left, right = (random.randint(0, 255) for _ in range(2))
    return ast.While(
        test=ast.Compare(
            left=ast.Constant(value=left),
            ops=[ast.Lt()],
            comparators=[ast.Constant(value=right)],
        ),
        body=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 1,
            ),
            ast.Break(lineno=lineno + 2),
        ],
        orelse=[
            ast.Assign(
                targets=[ast.Name(id="x", ctx=ast.Store())],
                value=ast.Constant(value=random.randint(0, 255)),
                lineno=lineno + 4,
            )
        ],
        lineno=lineno,
        end_lineno=lineno + 4,
    )


def _bytenode_30(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 5: 1})


def _bytenode_31(idx: int, lineno: int) -> ast.stmt:
    subject = random.randint(0, 255)
    first_value, second_value = random.sample(range(256), 2)
    return ast.Match(
        subject=ast.Constant(value=subject),
        cases=[
            ast.match_case(
                pattern=ast.MatchValue(value=ast.Constant(value=first_value)),
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 2,
                    )
                ],
            ),
            ast.match_case(
                pattern=ast.MatchValue(value=ast.Constant(value=second_value)),
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 4,
                    )
                ],
            ),
            ast.match_case(
                pattern=ast.MatchAs(),
                body=[
                    ast.Assign(
                        targets=[ast.Name(id="x", ctx=ast.Store())],
                        value=ast.Constant(value=random.randint(0, 255)),
                        lineno=lineno + 6,
                    )
                ],
            ),
        ],
        lineno=lineno,
        end_lineno=lineno + 6,
    )


def _bytenode_32(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 5})


def _bytenode_33(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 11: 1})


def _bytenode_34(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 17: 1})


def _bytenode_35(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 7: 1})


def _bytenode_36(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 2})


def _bytenode_37(idx: int, lineno: int) -> ast.stmt:
    start, stop = sorted(random.randint(0, 255) for _ in range(2))
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.SetComp(
            elt=ast.BinOp(
                left=ast.Name(id="x", ctx=ast.Load()),
                op=ast.Mult(),
                right=ast.Name(id="x", ctx=ast.Load()),
            ),
            generators=[
                ast.comprehension(
                    target=ast.Name(id="x", ctx=ast.Store()),
                    iter=ast.Call(
                        func=ast.Name(id="range", ctx=ast.Load()),
                        args=[ast.Constant(value=start), ast.Constant(value=stop)],
                        keywords=[],
                    ),
                    ifs=[],
                    is_async=0,
                )
            ],
        ),
        lineno=lineno,
    )


def _bytenode_38(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 19: 1})


def _bytenode_39(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 13: 1})


def _bytenode_40(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 5: 1})


def _bytenode_41(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Lambda(
            args=ast.arguments(
                posonlyargs=[],
                args=[ast.arg(arg="x")],
                kwonlyargs=[],
                kw_defaults=[],
                defaults=[],
            ),
            body=ast.Compare(
                left=ast.Name(id="x", ctx=ast.Load()),
                ops=[ast.Gt()],
                comparators=[ast.Constant(value=41)],
            ),
        ),
        lineno=lineno,
    )


def _bytenode_42(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 7: 1})


def _bytenode_43(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.JoinedStr(
            values=[
                ast.Constant(value=f"byte {idx} is "),
                ast.FormattedValue(
                    value=ast.Constant(value=random.randint(0, 255)),
                    conversion=-1,
                ),
            ]
        ),
        lineno=lineno,
    )


def _bytenode_44(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 11: 1})


def _bytenode_45(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 5: 1})


def _bytenode_46(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 23: 1})


def _bytenode_47(idx: int, lineno: int) -> ast.stmt:
    value = random.randint(0, 255)
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.TemplateStr(
            values=[
                ast.Constant(value=f"byte {idx} is "),
                ast.Interpolation(
                    value=ast.Constant(value=value),
                    str=str(value),
                    conversion=-1,
                ),
            ]
        ),
        lineno=lineno,
    )


def _bytenode_48(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 3: 1})


def _bytenode_49(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 2})


def _bytenode_50(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 2})


def _bytenode_51(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 17: 1})


def _bytenode_52(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 13: 1})


def _bytenode_53(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(
            value="".join(chr(random.randint(97, 122)) for _ in range(8))
        ),
        lineno=lineno,
    )


def _bytenode_54(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 3})


def _bytenode_55(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 11: 1})


def _bytenode_56(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 7: 1})


def _bytenode_57(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 19: 1})


def _bytenode_58(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 29: 1})


def _bytenode_59(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Set(
            elts=[ast.Constant(value=random.randint(0, 255)) for _ in range(3)]
        ),
        lineno=lineno,
    )


def _bytenode_60(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1, 5: 1})


def _bytenode_61(idx: int, lineno: int) -> ast.stmt:
    left, right = (random.randint(0, 255) for _ in range(2))
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Compare(
            left=ast.Constant(value=left),
            ops=[ast.Lt()],
            comparators=[ast.Constant(value=right)],
        ),
        lineno=lineno,
    )


def _bytenode_62(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 31: 1})


def _bytenode_63(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 7: 1})


def _bytenode_64(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 6})


def _bytenode_65(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 13: 1})


def _bytenode_66(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 11: 1})


def _bytenode_67(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=67),
        lineno=lineno,
    )


def _bytenode_68(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 17: 1})


def _bytenode_69(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 23: 1})


def _bytenode_70(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1, 7: 1})


def _bytenode_71(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=71),
        lineno=lineno,
    )


def _bytenode_72(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 3: 2})


def _bytenode_73(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=73),
        lineno=lineno,
    )


def _bytenode_74(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 37: 1})


def _bytenode_75(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 5: 2})


def _bytenode_76(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 19: 1})


def _bytenode_77(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 11: 1})


def _bytenode_78(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 13: 1})


def _bytenode_79(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=79),
        lineno=lineno,
    )


def _bytenode_80(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 5: 1})


def _bytenode_81(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 4})


def _bytenode_82(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 41: 1})


def _bytenode_83(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=83),
        lineno=lineno,
    )


def _bytenode_84(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1, 7: 1})


def _bytenode_85(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 17: 1})


def _bytenode_86(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 43: 1})


def _bytenode_87(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 29: 1})


def _bytenode_88(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 11: 1})


def _bytenode_89(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=89),
        lineno=lineno,
    )


def _bytenode_90(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 2, 5: 1})


def _bytenode_91(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 13: 1})


def _bytenode_92(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 23: 1})


def _bytenode_93(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 31: 1})


def _bytenode_94(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 47: 1})


def _bytenode_95(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 19: 1})


def _bytenode_96(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 5, 3: 1})


def _bytenode_97(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=97),
        lineno=lineno,
    )


def _bytenode_98(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 7: 2})


def _bytenode_99(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 11: 1})


def _bytenode_100(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 5: 2})


def _bytenode_101(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=101),
        lineno=lineno,
    )


def _bytenode_102(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 17: 1})


def _bytenode_103(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=103),
        lineno=lineno,
    )


def _bytenode_104(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 13: 1})


def _bytenode_105(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 5: 1, 7: 1})


def _bytenode_106(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 53: 1})


def _bytenode_107(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=107),
        lineno=lineno,
    )


def _bytenode_108(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 3})


def _bytenode_109(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=109),
        lineno=lineno,
    )


def _bytenode_110(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1, 11: 1})


def _bytenode_111(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 37: 1})


def _bytenode_112(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 7: 1})


def _bytenode_113(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=113),
        lineno=lineno,
    )


def _bytenode_114(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 19: 1})


def _bytenode_115(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 23: 1})


def _bytenode_116(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 29: 1})


def _bytenode_117(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 13: 1})


def _bytenode_118(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 59: 1})


def _bytenode_119(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 17: 1})


def _bytenode_120(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 3: 1, 5: 1})


def _bytenode_121(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {11: 2})


def _bytenode_122(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 61: 1})


def _bytenode_123(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 41: 1})


def _bytenode_124(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 31: 1})


def _bytenode_125(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 3})


def _bytenode_126(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 2, 7: 1})


def _bytenode_127(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=127),
        lineno=lineno,
    )


def _bytenode_128(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 7})


def _bytenode_129(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 43: 1})


def _bytenode_130(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1, 13: 1})


def _bytenode_131(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=131),
        lineno=lineno,
    )


def _bytenode_132(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1, 11: 1})


def _bytenode_133(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 19: 1})


def _bytenode_134(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 67: 1})


def _bytenode_135(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 3, 5: 1})


def _bytenode_136(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 17: 1})


def _bytenode_137(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=137),
        lineno=lineno,
    )


def _bytenode_138(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 23: 1})


def _bytenode_139(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=139),
        lineno=lineno,
    )


def _bytenode_140(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 5: 1, 7: 1})


def _bytenode_141(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 47: 1})


def _bytenode_142(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 71: 1})


def _bytenode_143(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {11: 1, 13: 1})


def _bytenode_144(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 3: 2})


def _bytenode_145(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 29: 1})


def _bytenode_146(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 73: 1})


def _bytenode_147(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 7: 2})


def _bytenode_148(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 37: 1})


def _bytenode_149(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=149),
        lineno=lineno,
    )


def _bytenode_150(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 5: 2})


def _bytenode_151(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=151),
        lineno=lineno,
    )


def _bytenode_152(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 19: 1})


def _bytenode_153(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 17: 1})


def _bytenode_154(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 7: 1, 11: 1})


def _bytenode_155(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 31: 1})


def _bytenode_156(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1, 13: 1})


def _bytenode_157(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=157),
        lineno=lineno,
    )


def _bytenode_158(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 79: 1})


def _bytenode_159(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 53: 1})


def _bytenode_160(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 5, 5: 1})


def _bytenode_161(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 23: 1})


def _bytenode_162(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 4})


def _bytenode_163(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=163),
        lineno=lineno,
    )


def _bytenode_164(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 41: 1})


def _bytenode_165(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 5: 1, 11: 1})


def _bytenode_166(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 83: 1})


def _bytenode_167(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=167),
        lineno=lineno,
    )


def _bytenode_168(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 3: 1, 7: 1})


def _bytenode_169(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {13: 2})


def _bytenode_170(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1, 17: 1})


def _bytenode_171(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 19: 1})


def _bytenode_172(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 43: 1})


def _bytenode_173(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=173),
        lineno=lineno,
    )


def _bytenode_174(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 29: 1})


def _bytenode_175(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 2, 7: 1})


def _bytenode_176(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 11: 1})


def _bytenode_177(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 59: 1})


def _bytenode_178(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 89: 1})


def _bytenode_179(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=179),
        lineno=lineno,
    )


def _bytenode_180(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 2, 5: 1})


def _bytenode_181(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=181),
        lineno=lineno,
    )


def _bytenode_182(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 7: 1, 13: 1})


def _bytenode_183(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 61: 1})


def _bytenode_184(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 23: 1})


def _bytenode_185(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 37: 1})


def _bytenode_186(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 31: 1})


def _bytenode_187(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {11: 1, 17: 1})


def _bytenode_188(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 47: 1})


def _bytenode_189(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 3, 7: 1})


def _bytenode_190(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1, 19: 1})


def _bytenode_191(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=191),
        lineno=lineno,
    )


def _bytenode_192(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 6, 3: 1})


def _bytenode_193(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=193),
        lineno=lineno,
    )


def _bytenode_194(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 97: 1})


def _bytenode_195(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 5: 1, 13: 1})


def _bytenode_196(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 7: 2})


def _bytenode_197(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=197),
        lineno=lineno,
    )


def _bytenode_198(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 2, 11: 1})


def _bytenode_199(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=199),
        lineno=lineno,
    )


def _bytenode_200(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 5: 2})


def _bytenode_201(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 67: 1})


def _bytenode_202(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 101: 1})


def _bytenode_203(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 29: 1})


def _bytenode_204(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1, 17: 1})


def _bytenode_205(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 41: 1})


def _bytenode_206(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 103: 1})


def _bytenode_207(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 23: 1})


def _bytenode_208(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 13: 1})


def _bytenode_209(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {11: 1, 19: 1})


def _bytenode_210(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 5: 1, 7: 1})


def _bytenode_211(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=211),
        lineno=lineno,
    )


def _bytenode_212(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 53: 1})


def _bytenode_213(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 71: 1})


def _bytenode_214(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 107: 1})


def _bytenode_215(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 43: 1})


def _bytenode_216(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 3: 3})


def _bytenode_217(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {7: 1, 31: 1})


def _bytenode_218(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 109: 1})


def _bytenode_219(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 73: 1})


def _bytenode_220(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 5: 1, 11: 1})


def _bytenode_221(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {13: 1, 17: 1})


def _bytenode_222(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 37: 1})


def _bytenode_223(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=223),
        lineno=lineno,
    )


def _bytenode_224(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 5, 7: 1})


def _bytenode_225(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 2, 5: 2})


def _bytenode_226(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 113: 1})


def _bytenode_227(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=227),
        lineno=lineno,
    )


def _bytenode_228(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 1, 19: 1})


def _bytenode_229(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=229),
        lineno=lineno,
    )


def _bytenode_230(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 1, 23: 1})


def _bytenode_231(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 7: 1, 11: 1})


def _bytenode_232(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 29: 1})


def _bytenode_233(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=233),
        lineno=lineno,
    )


def _bytenode_234(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 2, 13: 1})


def _bytenode_235(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 47: 1})


def _bytenode_236(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 59: 1})


def _bytenode_237(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 79: 1})


def _bytenode_238(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 7: 1, 17: 1})


def _bytenode_239(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=239),
        lineno=lineno,
    )


def _bytenode_240(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 4, 3: 1, 5: 1})


def _bytenode_241(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=241),
        lineno=lineno,
    )


def _bytenode_242(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 11: 2})


def _bytenode_243(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 5})


def _bytenode_244(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 61: 1})


def _bytenode_245(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {5: 1, 7: 2})


def _bytenode_246(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 3: 1, 41: 1})


def _bytenode_247(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {13: 1, 19: 1})


def _bytenode_248(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 3, 31: 1})


def _bytenode_249(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 83: 1})


def _bytenode_250(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 5: 3})


def _bytenode_251(idx: int, lineno: int) -> ast.stmt:
    return ast.Assign(
        targets=[ast.Name(id="x", ctx=ast.Store())],
        value=ast.Constant(value=251),
        lineno=lineno,
    )


def _bytenode_252(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 2, 3: 2, 7: 1})


def _bytenode_253(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {11: 1, 23: 1})


def _bytenode_254(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {2: 1, 127: 1})


def _bytenode_255(idx: int, lineno: int) -> ast.stmt:
    return _create_function_def(idx, lineno, {3: 1, 5: 1, 17: 1})


_byte_to_ast: dict[int, Callable[[int, int], ast.stmt]] = {
    0: _bytenode_0,
    1: _bytenode_1,
    2: _bytenode_2,
    3: _bytenode_3,
    4: _bytenode_4,
    5: _bytenode_5,
    6: _bytenode_6,
    7: _bytenode_7,
    8: _bytenode_8,
    9: _bytenode_9,
    10: _bytenode_10,
    11: _bytenode_11,
    12: _bytenode_12,
    13: _bytenode_13,
    14: _bytenode_14,
    15: _bytenode_15,
    16: _bytenode_16,
    17: _bytenode_17,
    18: _bytenode_18,
    19: _bytenode_19,
    20: _bytenode_20,
    21: _bytenode_21,
    22: _bytenode_22,
    23: _bytenode_23,
    24: _bytenode_24,
    25: _bytenode_25,
    26: _bytenode_26,
    27: _bytenode_27,
    28: _bytenode_28,
    29: _bytenode_29,
    30: _bytenode_30,
    31: _bytenode_31,
    32: _bytenode_32,
    33: _bytenode_33,
    34: _bytenode_34,
    35: _bytenode_35,
    36: _bytenode_36,
    37: _bytenode_37,
    38: _bytenode_38,
    39: _bytenode_39,
    40: _bytenode_40,
    41: _bytenode_41,
    42: _bytenode_42,
    43: _bytenode_43,
    44: _bytenode_44,
    45: _bytenode_45,
    46: _bytenode_46,
    47: _bytenode_47,
    48: _bytenode_48,
    49: _bytenode_49,
    50: _bytenode_50,
    51: _bytenode_51,
    52: _bytenode_52,
    53: _bytenode_53,
    54: _bytenode_54,
    55: _bytenode_55,
    56: _bytenode_56,
    57: _bytenode_57,
    58: _bytenode_58,
    59: _bytenode_59,
    60: _bytenode_60,
    61: _bytenode_61,
    62: _bytenode_62,
    63: _bytenode_63,
    64: _bytenode_64,
    65: _bytenode_65,
    66: _bytenode_66,
    67: _bytenode_67,
    68: _bytenode_68,
    69: _bytenode_69,
    70: _bytenode_70,
    71: _bytenode_71,
    72: _bytenode_72,
    73: _bytenode_73,
    74: _bytenode_74,
    75: _bytenode_75,
    76: _bytenode_76,
    77: _bytenode_77,
    78: _bytenode_78,
    79: _bytenode_79,
    80: _bytenode_80,
    81: _bytenode_81,
    82: _bytenode_82,
    83: _bytenode_83,
    84: _bytenode_84,
    85: _bytenode_85,
    86: _bytenode_86,
    87: _bytenode_87,
    88: _bytenode_88,
    89: _bytenode_89,
    90: _bytenode_90,
    91: _bytenode_91,
    92: _bytenode_92,
    93: _bytenode_93,
    94: _bytenode_94,
    95: _bytenode_95,
    96: _bytenode_96,
    97: _bytenode_97,
    98: _bytenode_98,
    99: _bytenode_99,
    100: _bytenode_100,
    101: _bytenode_101,
    102: _bytenode_102,
    103: _bytenode_103,
    104: _bytenode_104,
    105: _bytenode_105,
    106: _bytenode_106,
    107: _bytenode_107,
    108: _bytenode_108,
    109: _bytenode_109,
    110: _bytenode_110,
    111: _bytenode_111,
    112: _bytenode_112,
    113: _bytenode_113,
    114: _bytenode_114,
    115: _bytenode_115,
    116: _bytenode_116,
    117: _bytenode_117,
    118: _bytenode_118,
    119: _bytenode_119,
    120: _bytenode_120,
    121: _bytenode_121,
    122: _bytenode_122,
    123: _bytenode_123,
    124: _bytenode_124,
    125: _bytenode_125,
    126: _bytenode_126,
    127: _bytenode_127,
    128: _bytenode_128,
    129: _bytenode_129,
    130: _bytenode_130,
    131: _bytenode_131,
    132: _bytenode_132,
    133: _bytenode_133,
    134: _bytenode_134,
    135: _bytenode_135,
    136: _bytenode_136,
    137: _bytenode_137,
    138: _bytenode_138,
    139: _bytenode_139,
    140: _bytenode_140,
    141: _bytenode_141,
    142: _bytenode_142,
    143: _bytenode_143,
    144: _bytenode_144,
    145: _bytenode_145,
    146: _bytenode_146,
    147: _bytenode_147,
    148: _bytenode_148,
    149: _bytenode_149,
    150: _bytenode_150,
    151: _bytenode_151,
    152: _bytenode_152,
    153: _bytenode_153,
    154: _bytenode_154,
    155: _bytenode_155,
    156: _bytenode_156,
    157: _bytenode_157,
    158: _bytenode_158,
    159: _bytenode_159,
    160: _bytenode_160,
    161: _bytenode_161,
    162: _bytenode_162,
    163: _bytenode_163,
    164: _bytenode_164,
    165: _bytenode_165,
    166: _bytenode_166,
    167: _bytenode_167,
    168: _bytenode_168,
    169: _bytenode_169,
    170: _bytenode_170,
    171: _bytenode_171,
    172: _bytenode_172,
    173: _bytenode_173,
    174: _bytenode_174,
    175: _bytenode_175,
    176: _bytenode_176,
    177: _bytenode_177,
    178: _bytenode_178,
    179: _bytenode_179,
    180: _bytenode_180,
    181: _bytenode_181,
    182: _bytenode_182,
    183: _bytenode_183,
    184: _bytenode_184,
    185: _bytenode_185,
    186: _bytenode_186,
    187: _bytenode_187,
    188: _bytenode_188,
    189: _bytenode_189,
    190: _bytenode_190,
    191: _bytenode_191,
    192: _bytenode_192,
    193: _bytenode_193,
    194: _bytenode_194,
    195: _bytenode_195,
    196: _bytenode_196,
    197: _bytenode_197,
    198: _bytenode_198,
    199: _bytenode_199,
    200: _bytenode_200,
    201: _bytenode_201,
    202: _bytenode_202,
    203: _bytenode_203,
    204: _bytenode_204,
    205: _bytenode_205,
    206: _bytenode_206,
    207: _bytenode_207,
    208: _bytenode_208,
    209: _bytenode_209,
    210: _bytenode_210,
    211: _bytenode_211,
    212: _bytenode_212,
    213: _bytenode_213,
    214: _bytenode_214,
    215: _bytenode_215,
    216: _bytenode_216,
    217: _bytenode_217,
    218: _bytenode_218,
    219: _bytenode_219,
    220: _bytenode_220,
    221: _bytenode_221,
    222: _bytenode_222,
    223: _bytenode_223,
    224: _bytenode_224,
    225: _bytenode_225,
    226: _bytenode_226,
    227: _bytenode_227,
    228: _bytenode_228,
    229: _bytenode_229,
    230: _bytenode_230,
    231: _bytenode_231,
    232: _bytenode_232,
    233: _bytenode_233,
    234: _bytenode_234,
    235: _bytenode_235,
    236: _bytenode_236,
    237: _bytenode_237,
    238: _bytenode_238,
    239: _bytenode_239,
    240: _bytenode_240,
    241: _bytenode_241,
    242: _bytenode_242,
    243: _bytenode_243,
    244: _bytenode_244,
    245: _bytenode_245,
    246: _bytenode_246,
    247: _bytenode_247,
    248: _bytenode_248,
    249: _bytenode_249,
    250: _bytenode_250,
    251: _bytenode_251,
    252: _bytenode_252,
    253: _bytenode_253,
    254: _bytenode_254,
    255: _bytenode_255,
}


def bytes_to_ast(datum: int, idx: int, lineno: int) -> tuple[ast.stmt, int]:
    node = _byte_to_ast[datum](idx, lineno)
    return node, (node.end_lineno or node.lineno) + 1
