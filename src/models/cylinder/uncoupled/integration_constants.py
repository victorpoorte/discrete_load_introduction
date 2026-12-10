import numpy as np

from .phi_terms import create_n_array
from .in_plane_equilibrium_terms import compute_alpha

# Boundary condition with function in x
def traverse_stress_integration_constant(An_terms, Cn, phis, radius, number_of_loading_points, x, theta):
    
    # Supporting variables
    n = create_n_array(phis)
    alpha = compute_alpha(number_of_loading_points)
    
    return  (
        An_terms
        * (phis[0] ** 2 * np.exp(phis[0] * x) + Cn * phis[1] ** 2 * np.exp(phis[1] * x))
        * (2 * radius / n) ** 2
        * np.cos(n * alpha / 4)
    )


def shear_stress_integration_constant(An_terms, Cn, phis, x, theta):
    return  0

def compute_Cn_terms(phis):
    return - phis[0] / phis[1]


def main():
    pass


if __name__ == "__main__":
    main()


# End