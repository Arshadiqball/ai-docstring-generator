"""Insert a docstring when a function does not have one."""
from __future__ import annotations
import ast

def add_docstrings(source: str) -> str:
    tree = ast.parse(source)
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
    if not functions:
        raise ValueError("no function found")
    lines = source.splitlines()
    shift = 0
    for node in functions:
        if ast.get_docstring(node) or node.name.startswith("_"):
            continue
        words = node.name.replace("_", " ")
        doc = f'    """{words[:1].upper() + words[1:]}."""'
        insert_at = node.body[0].lineno - 1 + shift
        lines.insert(insert_at, doc)
        shift += 1
    return "\\n".join(lines) + ("\\n" if source.endswith("\\n") else "")

def main() -> None:
    print(add_docstrings("def score_rows():\\n    return 1\\n"))

if __name__ == "__main__":
    main()
