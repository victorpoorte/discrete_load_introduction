from ..stress_functions import stress_x, stress_y, stress_xy
from ..integration_constants import traverse_stress_integration_constant, shear_stress_integration_constant, compute_Cn_terms
from ..phi_terms import compute_phis, compute_beta, compute_gamma
from ..average_stress import compute_Ko
from ..model import FunctionSet

from .summation_terms import compute_An_terms


FLAT_PLATE_MULTI_LOADED_FUNCTIONS = FunctionSet(
    compute_beta,
    compute_gamma,
    compute_Ko,
    compute_phis,
    compute_Cn_terms,
    compute_An_terms,
    stress_x,
    stress_y,
    stress_xy,
    traverse_stress_integration_constant,
    shear_stress_integration_constant
)