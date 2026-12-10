import os
import pathlib
import importlib.util
from typing import Protocol
import numpy as np

from .analytical_derivation.solution_writer import FunctionsModule

from .integration_functions.path_2_functions import PATH_TO_FUNCTIONS
from .analytical_derivation.roots.solution_pair_factory import define_solution_pair

from .root_classification import RootTypes


class InPlane(Protocol):
    def define_variables_to_substitute(self, phi: np.ndarray) -> dict:
        ...

class OutOfPlane(InPlane):
    ...

class SolvedSolutionPair:
    supported_solutions = RootTypes().supported_solutions

    def __init__(self, in_plane: InPlane, out_of_plane: OutOfPlane, name: str, functions: FunctionsModule) -> None:
        self._name = name
        self._in_plane = in_plane
        self._out_of_plane = out_of_plane

        self.functions = functions
        self._unpack_functions()

    def f_x(self, x: np.ndarray, phi_i, phi_o, common_kwargs: dict) -> np.ndarray:
        kwargs = {
            **common_kwargs,
            **self._in_plane.define_variables_to_substitute(phi_i),
            **self._out_of_plane.define_variables_to_substitute(phi_o),
        }
        return self._f_x(x, kwargs)

    def df_dx(self, x: np.ndarray, phi_i, phi_o, common_kwargs: dict) -> np.ndarray:
        kwargs = {
            **common_kwargs,
            **self._in_plane.define_variables_to_substitute(phi_i),
            **self._out_of_plane.define_variables_to_substitute(phi_o),
        }
        return self._df_dx(x, kwargs)

    def d2f_dx2(self, x: np.ndarray, phi_i, phi_o, common_kwargs: dict) -> np.ndarray:
        kwargs = {
            **common_kwargs,
            **self._in_plane.define_variables_to_substitute(phi_i),
            **self._out_of_plane.define_variables_to_substitute(phi_o),
        }
        return self._d2f_dx2(x, kwargs)

    def g_x(self, x: np.ndarray, kwargs: dict) -> np.ndarray:
        return self._g_x(x, kwargs)
    
    def _unpack_functions(self):
        self._f_x = self.functions.f_x
        self._df_dx = self.functions.df_dx
        self._d2f_dx2 = self.functions.d2f_dx2
        self._g_x = self.functions.g_x

class NullSolvedSolutionPair:

    def f_x(self, x: np.ndarray, phi_i, phi_o, common_kwargs: dict) -> np.ndarray:
        return np.zeros_like(x)
    
    def df_dx(self, x: np.ndarray, phi_i, phi_o, common_kwargs: dict) -> np.ndarray:
        return np.zeros_like(x)
    
    def d2f_dx2(self, x: np.ndarray, phi_i, phi_o, common_kwargs: dict) -> np.ndarray:
        return np.zeros_like(x)

    def g_x(self, x: np.ndarray, kwargs: dict) -> np.ndarray:
        return np.zeros_like(x)

class SolvedSolutionPairFactory:

    supported_solutions = RootTypes().supported_solutions

    def __init__(self) -> None:
        self._load_solutions()

    def get(self, solution_type: str) -> SolvedSolutionPair:
        return self.solutions.get(solution_type, NullSolvedSolutionPair())
    
    def _load_solutions(self):
        self.solutions = {
            pair: self._create_solution(pair)
            for pair in self.supported_solutions
        }

        return self.solutions
    
    def _create_solution(self, solution_type: str) -> SolvedSolutionPair:
        module = self._load_functions_module(solution_type)
        in_plane, out_of_plane = define_solution_pair(solution_type)
        return SolvedSolutionPair(in_plane, out_of_plane, solution_type, module)
        
    def _load_functions_module(self, solution_type: str) -> FunctionsModule:
        # Build path to the Python file
        function_path = pathlib.Path(os.getcwd(), *PATH_TO_FUNCTIONS, f"{solution_type}.py")  # e.g. functions/complex.py

        module_name = f"function_module_{solution_type}"

        # Load spec and module
        spec = importlib.util.spec_from_file_location(module_name, str(function_path))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # Access the functions
        return module

# End