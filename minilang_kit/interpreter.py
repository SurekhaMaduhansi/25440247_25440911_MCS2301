"""Interpreter for MiniLang (Task 4) - TO BE WRITTEN.

scope is 'static' or 'dynamic'. Raise RuntimeErrorML(message) for run-time
errors such as division by zero.

Integer division rounds toward zero, so (0 - 7) / 2 is -3. Python's // rounds
down (-7 // 2 is -4), so do not use it directly for negative operands.
A negative exponent in ^ is a run-time error.
"""

#Implement interpreter with static and dynamic scoping
from .ast_nodes import (
    Node, Num, Bool, Var, BinOp,
    Not, Let, If, FunDef, Call, Neg, Max
)
from .errors import RuntimeErrorML


def evaluate(node: Node, env: dict, scope: str):

    if scope not in {"static", "dynamic"}:
        raise RuntimeErrorML(f"Unknown scope: {scope}")

    # Integer values
    if isinstance(node, Num):
        return node.value

    # Boolean values
    if isinstance(node, Bool):
        return node.value

    # Variables
    if isinstance(node, Var):
        if node.name not in env:
            raise RuntimeErrorML(f"Undefined variable: {node.name}")
        return env[node.name]

    # Unary negation
    if isinstance(node, Neg):
        value = evaluate(node.expr, env, scope)

        if isinstance(value, bool) or not isinstance(value, int):
            raise RuntimeErrorML("Unary negation requires an integer")

        return -value

    # Boolean NOT
    if isinstance(node, Not):
        value = evaluate(node.expr, env, scope)

        if not isinstance(value, bool):
            raise RuntimeErrorML("NOT requires a Boolean")

        return not value

    # Binary operations
    if isinstance(node, BinOp):

        # Short-circuit AND
        if node.op == "and":
            left = evaluate(node.left, env, scope)

            if not isinstance(left, bool):
                raise RuntimeErrorML("AND requires Booleans")

            if not left:
                return False

            right = evaluate(node.right, env, scope)

            if not isinstance(right, bool):
                raise RuntimeErrorML("AND requires Booleans")

            return right

        # Short-circuit OR
        if node.op == "or":
            left = evaluate(node.left, env, scope)

            if not isinstance(left, bool):
                raise RuntimeErrorML("OR requires Booleans")

            if left:
                return True

            right = evaluate(node.right, env, scope)

            if not isinstance(right, bool):
                raise RuntimeErrorML("OR requires Booleans")

            return right

        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)

        # Equality
        if node.op == "==":
            return type(left) is type(right) and left == right

        if node.op == "!=":
            return type(left) is type(right) and left != right

        # Boolean XOR
        if node.op == "xor":
            if not isinstance(left, bool) or not isinstance(right, bool):
                raise RuntimeErrorML("XOR requires Booleans")
            return left != right

        # Integer comparisons
        if node.op in {"<", "<=", ">", ">="}:
            if (
                isinstance(left, bool) or not isinstance(left, int)
                or isinstance(right, bool) or not isinstance(right, int)
            ):
                raise RuntimeErrorML("Comparison requires integers")

            if node.op == "<":
                return left < right
            if node.op == "<=":
                return left <= right
            if node.op == ">":
                return left > right
            return left >= right

        # Arithmetic operations
        if node.op in {"+", "-", "*", "/", "^", "%"}:

            if (
                isinstance(left, bool) or not isinstance(left, int)
                or isinstance(right, bool) or not isinstance(right, int)
            ):
                raise RuntimeErrorML(
                    f"Operator {node.op} requires integers"
                )

            if node.op == "+":
                return left + right

            if node.op == "-":
                return left - right

            if node.op == "*":
                return left * right

            if node.op == "/":
                if right == 0:
                    raise RuntimeErrorML("Division by zero")

                # Integer division rounded towards zero
                quotient = abs(left) // abs(right)

                if (left < 0) != (right < 0):
                    quotient = -quotient

                return quotient

            if node.op == "^":
                if right < 0:
                    raise RuntimeErrorML(
                        "Negative exponent is not allowed"
                    )

                return left ** right


            if node.op == "%":
                if right == 0:
                    raise RuntimeErrorML("Modulo by zero")

                remainder = abs(left) % abs(right)

                if left < 0:
                    remainder = -remainder

                return remainder

        raise RuntimeErrorML(f"Unknown operator: {node.op}")

    # Maximum of two integers (variant construct)
    if isinstance(node, Max):
        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)

        if (
            isinstance(left, bool) or not isinstance(left, int)
            or isinstance(right, bool) or not isinstance(right, int)
        ):
            raise RuntimeErrorML("max requires integers")

        return max(left, right)

    # Let expression
    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)

        new_env = env.copy()
        new_env[node.name] = value

        return evaluate(node.body, new_env, scope)

    # If expression
    if isinstance(node, If):
        condition = evaluate(node.cond, env, scope)

        if not isinstance(condition, bool):
            raise RuntimeErrorML("If condition must be Boolean")

        if condition:
            return evaluate(node.then_branch, env, scope)

        return evaluate(node.else_branch, env, scope)

    # Function definition
    if isinstance(node, FunDef):

        function = {
            "__minilang_function__": True,
            "param": node.param,
            "body": node.body,
            "env": env.copy() if scope == "static" else None
        }

        new_env = env.copy()
        new_env[node.name] = function

        return evaluate(node.rest, new_env, scope)

    # Function call
    if isinstance(node, Call):

        if node.name not in env:
            raise RuntimeErrorML(
                f"Undefined function: {node.name}"
            )

        function = env[node.name]

        if not isinstance(function, dict) or not function.get(
            "__minilang_function__"
        ):
            raise RuntimeErrorML(
                f"{node.name} is not a function"
            )

        argument = evaluate(node.arg, env, scope)

        if isinstance(argument, bool) or not isinstance(argument, int):
            raise RuntimeErrorML(
                "Function argument must be an integer"
            )

        # Select the environment according to the scoping rule
        if scope == "static":
            call_env = function["env"].copy()
        else:
            call_env = env.copy()

        call_env[function["param"]] = argument

        return evaluate(function["body"], call_env, scope)

    raise RuntimeErrorML(
        f"Unknown expression type: {type(node).__name__}"
    )


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)

