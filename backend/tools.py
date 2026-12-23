"""
tools.py: The two tools the agent can use, note search and calculator.
The agent reads each function's docstring to decide when to use it.
"""
import ast
import operator

from langchain_core.tools import tool

from rag import find_notes

# Only these maths operations are allowed
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
}


# Safely works out one part of a maths expression (no eval)
def evaluate(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate(node.left), evaluate(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate(node.operand))
    raise ValueError("Unsupported expression")


# Tool 1: searches the user's notes
@tool
def search_notes(query: str) -> str:
    """Search the user's notes. Use for questions about their notes or study topics."""
    return find_notes(query)


# Tool 2: does arithmetic
@tool
def calculator(expression: str) -> str:
    """Calculate arithmetic such as '45 * 12'. Supports + - * / % and brackets."""
    try:
        return str(evaluate(ast.parse(expression, mode="eval").body))
    except Exception:
        return "Could not calculate that expression."
