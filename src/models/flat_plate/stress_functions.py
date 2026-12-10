import numpy as np

from .phi_terms import create_n_array


def stress_x(An_terms, Ko, Cn, phis, plate_width, x, y):
    n = create_n_array(phis)

    return Ko + np.sum(
        An_terms
        * (np.exp(phis[0] * x) + Cn * np.exp(phis[1] * x))
        * np.cos(n * np.pi * y / plate_width),
        axis=0
    )

def stress_y(An_terms, Cn, phis, plate_width, integration_constant, traverse_stress, x, y):
    n = create_n_array(phis)

    return traverse_stress + np.sum(
        integration_constant
        - An_terms
        * (phis[0] ** 2 * np.exp(phis[0] * x) + Cn * phis[1] ** 2 * np.exp(phis[1] * x))
        * (plate_width / (n * np.pi)) ** 2
        * np.cos(n * np.pi * y / plate_width),
        axis=0
    )

def stress_xy(An_terms, Cn, phis, plate_width, integration_constant, x, y):
    n = create_n_array(phis)

    return np.sum(
        integration_constant
        - An_terms
        * (phis[0] * np.exp(phis[0] * x) + Cn * phis[1] * np.exp(phis[1] * x))
        * (plate_width / (n * np.pi))
        * np.sin(n * np.pi * y / plate_width),
        axis=0
    )


def main():
    pass


if __name__ == "__main__":
    main()

# End
    