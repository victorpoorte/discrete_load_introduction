from typing import Protocol
import numpy as np

from .trigonometric_argument import trigonometric_term
from .symbols import CoordinateSymbols, DimensionsSymbols, LoadingSymbols

class SolvedSolutionPair(Protocol):
    def f_x(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...

    def df_dx(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...

    def d2f_dx2(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...

    def g_x(self, x: np.ndarray, **kwargs) -> np.ndarray:
        ...



class SummationTerm:
    def __init__(self, n: int, solution_pair: SolvedSolutionPair, phi_i, phi_o, common_sub_values):
        self.n = n
        self.phi_i = phi_i
        self.phi_o = phi_o
        self.common_sub_values = common_sub_values
        self.solution_pair = solution_pair

        self.trig_term = trigonometric_term(
            self.common_sub_values[DimensionsSymbols.radius],
            self.n,
            self.common_sub_values[LoadingSymbols.section_angle],
        )

        self.common_sub_values[CoordinateSymbols.trig_term] = self.trig_term

    def f_x(self, x: np.ndarray) -> np.ndarray:
        return self.solution_pair.f_x(x, self.phi_i, self.phi_o,  self.common_sub_values)

    def df_dx(self, x: np.ndarray) -> np.ndarray:
        return self.solution_pair.df_dx(x, self.phi_i, self.phi_o,  self.common_sub_values)

    def d2f_dx2(self, x: np.ndarray) -> np.ndarray:
        return self.solution_pair.d2f_dx2(x, self.phi_i, self.phi_o,  self.common_sub_values)
    
    def g_x(self, x: np.ndarray) -> np.ndarray:
        return self.solution_pair.g_x(x, self.phi_i, self.phi_o,  self.common_sub_values)


class SummationTerms:

    def __init__(self, summation_terms: list[SummationTerm]) -> None:
        self.terms = summation_terms

    def _func_in_x(self, x: np.ndarray, func_name: str) -> np.ndarray:
        """
        Applies a specified function (by name) from each SummationTerm object
        to the input x and returns the result as an array.

        Args:
            x (np.ndarray): Input array.
            func_name (str): Name of the function to call on each term.

        Returns:
            np.ndarray: Computed results from all terms.
        """
        return np.array([getattr(term, func_name)(x) for term in self.terms])

    def f_x(self, x: np.ndarray) -> np.ndarray:
        return self._func_in_x(x, "f_x")

    def df_dx(self, x: np.ndarray) -> np.ndarray:
        return self._func_in_x(x, "df_dx")

    def d2f_dx2(self, x: np.ndarray) -> np.ndarray:
        return self._func_in_x(x, "d2f_dx2")

    def g_x(self, x: np.ndarray) -> np.ndarray:
        return self._func_in_x(x, "g_x")

    def dg_dx(self, x: np.ndarray) -> np.ndarray:
        return self._func_in_x(x, "dg_dx")

# End