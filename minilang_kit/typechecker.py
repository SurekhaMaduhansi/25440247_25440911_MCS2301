
"""Type checker for MiniLang (Task 3).

The environment maps variable names to their types.
The returned value is the synthesised type of each expression.
"""

from .ast_nodes import (
    Node, Num, Bool, Var, BinOp,
    Not, Let, If, FunDef, Call, Neg, Max
)
from .errors import TypeCheckError


INT, BOOL, FUN = "int", "bool", "int -> int"


def type_of(node: Node, env: dict[str, str]) -> str:

    # Integer values
    if isinstance(node, Num):
        return INT

    # Boolean values
    if isinstance(node, Bool):
        return BOOL

    # Variables
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"Undefined variable: {node.name}")
        return env[node.name]

    # Unary negation
    if isinstance(node, Neg):
        if type_of(node.expr, env) != INT:
            raise TypeCheckError("Unary negation requires an integer")
        return INT

    # Boolean NOT
    if isinstance(node, Not):
        if type_of(node.expr, env) != BOOL:
            raise TypeCheckError("NOT requires a Boolean")
        return BOOL

    # Binary operations
    if isinstance(node, BinOp):
        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)

        # Arithmetic operators
        if node.op in {"+", "-", "*", "/", "^", "%"}:
            if left_type != INT or right_type != INT:
                raise TypeCheckError(
                    f"Operator {node.op} requires two integers"
                )
            return INT

        # Integer comparisons
        if node.op in {"<", "<=", ">", ">="}:
            if left_type != INT or right_type != INT:
                raise TypeCheckError(
                    f"Operator {node.op} requires two integers"
                )
            return BOOL

        # Equality comparisons
        if node.op in {"==", "!="}:
            if left_type != right_type:
                raise TypeCheckError(
                    f"Operator {node.op} requires matching types"
                )
            return BOOL

        # Boolean operators
        if node.op in {"and", "or", "xor"}:
            if left_type != BOOL or right_type != BOOL:
                raise TypeCheckError(
                    f"Operator {node.op} requires two Booleans"
                )
            return BOOL

        raise TypeCheckError(f"Unknown operator: {node.op}")

    # Maximum of two integers (variant construct)
    if isinstance(node, Max):
        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)

        if left_type != INT or right_type != INT:
            raise TypeCheckError("max requires two integers")

        return INT

    # Let expression
    if isinstance(node, Let):
        value_type = type_of(node.value, env)

        new_env = env.copy()
        new_env[node.name] = value_type

        return type_of(node.body, new_env)

    # If expression
    if isinstance(node, If):
        condition_type = type_of(node.cond, env)

        if condition_type != BOOL:
            raise TypeCheckError("If condition must be Boolean")

        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)

        if then_type != else_type:
            raise TypeCheckError(
                "If branches must have matching types"
            )

        return then_type

    # Function definition
    if isinstance(node, FunDef):
        new_env = env.copy()

        # MiniLang functions accept integer parameters
        new_env[node.param] = INT

        body_type = type_of(node.body, new_env)

        if body_type != INT:
            raise TypeCheckError(
                "Function body must return an integer"
            )

        new_env[node.name] = FUN

        return type_of(node.rest, new_env)

    # Function call
    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(
                f"Undefined function: {node.name}"
            )

        if env[node.name] != FUN:
            raise TypeCheckError(
                f"{node.name} is not a function"
            )

        argument_type = type_of(node.arg, env)

        if argument_type != INT:
            raise TypeCheckError(
                "Function argument must be an integer"
            )

        return INT

    raise TypeCheckError(
        f"Unknown expression type: {type(node).__name__}"
    )


def check(node: Node) -> str:
    return type_of(node, {})
