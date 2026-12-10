from dataclasses import dataclass
from typing import Callable

@dataclass
class FunctionSet:
    compute_beta: Callable
    compute_gamma: Callable
    compute_Ko: Callable
    compute_phis: Callable
    compute_Cn_terms: Callable
    compute_An_terms: Callable
    stress_x: Callable
    stress_y: Callable
    stress_xy: Callable
    transverse_integration_constant: Callable
    shear_integration_constant: Callable