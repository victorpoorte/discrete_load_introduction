import os
import pathlib

import sympy as sp
import numpy as np

from typing import TextIO

from ..integration_functions.path_2_functions import PATH_TO_FUNCTIONS

from ..symbols import PATH_2_SYMBOLS, SYMBOL_OPTIONS, CoordinateSymbols

class FunctionsModule:
    def f_x(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...

    def df_dx(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...

    def d2f_dx2(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...

    def g_x(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...


class SolvedModel:
    functions_to_write: list[tuple[str, sp.Expr]]


def write_solution(name: str, solution: SolvedModel):

    # Define directory (path) and file name (based on solution type)
    wdr = os.getcwd()
    path = pathlib.Path(wdr, *PATH_TO_FUNCTIONS,)
    file_name = f"{name}.py"

    if not os.path.exists(path):
        os.mkdir(path)
        
    file_path = os.path.join(path, file_name)

    with open(file_path, "w") as f:
        write_import_statements(f)
        write_functions(solution, f)
    
    replace_math_with_numpy(file_path)

def write_functions(solution: SolvedModel, f: TextIO):
    for func_name, func in solution.functions_to_write:              
        params = func.free_symbols
        params.remove(CoordinateSymbols.x)
        cse_subs, cse_expr = sp.cse(func)
        generate_function(cse_subs, cse_expr[0], f, params, func_name)

def replace_math_with_numpy(file_path: str):
    with open(file_path, "r") as f:
        filedata = f.read()

    filedata = filedata.replace("math.", "np.")

    with open(file_path, "w") as f:
        f.write(filedata)

def write_import_statements(f: TextIO):

    # Normal imports
    imports = ["math", "builtins"]
    for imp in imports:
        f.write(f"import {imp}\n")
        
    f.write("\n")

    # Import as statements
    as_imports = [("numpy", "np")]
    for imp, alibi in as_imports:
        f.write(f"import {imp} as {alibi}\n")

    f.write("\n")

    # Import all the symbols classes
    f.write(
        f"from {".".join(PATH_2_SYMBOLS)} import " + ", ".join([option.__class__.__name__ for option in SYMBOL_OPTIONS]) + "\n"
    )


def generate_function(subs: list[tuple], expr: sp.Expr, file: TextIO, input_symbols: list[str], func_name: str):

    file.write("\n")

    # Write function header
    file.write(f"def {func_name}(x, kwargs):\n")

    # Unpack the kwargs dictionary with required symbols
    file.write("\n\t# Unpack kwargs\n")
    for arg in input_symbols:
        def get_key(key):
            for option in SYMBOL_OPTIONS:
                attr = getattr(option, str(key), None)
                if attr is not None:
                    return f"{option.__class__.__name__}.{key}"
            raise ValueError(f"Symbol: '{arg}' not found")
        file.write(f"\t{arg} = kwargs.get({get_key(arg)})\n")
    
    file.write("\n")
    
    # Write function body, mainly all the simplified factors
    for var, sub_expr in subs:
        file.write(f"\t{var} = {sp.printing.pycode(sub_expr)}\n")

    # Compute and return value
    file.write(f"\treturn {sp.printing.pycode(expr)}\n")

