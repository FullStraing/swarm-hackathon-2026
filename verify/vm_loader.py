"""Load a Space Race VM program locally with the VM's builtins injected."""
from __future__ import annotations

import math
from pathlib import Path

FORBIDDEN = (" is ", "lambda", "try:", "except", "class ", "global ", "nonlocal ",
             "yield", "assert ", "//=", "%=", "**=", "import os", "import sys")

VM_BUILTINS = {
    "math": math, "abs": abs, "fabs": math.fabs, "sqrt": math.sqrt, "sin": math.sin,
    "cos": math.cos, "tan": math.tan, "asin": math.asin, "acos": math.acos,
    "atan": math.atan, "atan2": math.atan2, "hypot": math.hypot, "exp": math.exp,
    "log": math.log, "log10": math.log10, "pow": pow, "floor": math.floor,
    "ceil": math.ceil, "round": round, "radians": math.radians, "degrees": math.degrees,
    "clamp": lambda x, lo, hi: max(lo, min(hi, x)), "min": min, "max": max, "sum": sum,
    "len": len, "int": int, "float": float, "bool": bool, "isnan": math.isnan,
    "isinf": math.isinf, "range": range,
}
MAX_SOURCE_BYTES = 24_576


def lint(source: str) -> list[str]:
    """Return VM-subset violations found by a cheap textual scan."""
    problems = [f"forbidden token: {tok.strip()}" for tok in FORBIDDEN if tok in source]
    if len(source.encode()) > MAX_SOURCE_BYTES:
        problems.append("source exceeds 24,576 bytes")
    return problems


def load_step(path: str | Path, entry: str = "step"):
    """Compile the program and return its entry function."""
    source = Path(path).read_text()
    problems = lint(source)
    if problems:
        raise ValueError(f"{path}: VM lint failed: {problems}")
    namespace = {"__builtins__": {}, **VM_BUILTINS}
    exec(compile(source, str(path), "exec"), namespace)
    if entry not in namespace:
        raise ValueError(f"{path}: missing entry point {entry}()")
    return namespace[entry]
