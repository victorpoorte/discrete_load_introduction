import numpy as np
from .phi_terms import create_n_array


def stress_x(An_terms, Ko, Cn, phis, x, theta):
    n = create_n_array(phis)

    return Ko + np.sum(
            An_terms
            * (np.exp(phis[0] * x) + Cn * np.exp(phis[1] * x))
            * np.cos(n * theta / 2),
            axis=0
        )

def stress_theta(An_terms, Cn, phis, radius, integration_constant, traverse_stress, f_x, x, theta):
    n = create_n_array(phis)

    return traverse_stress + f_x + np.sum(
        integration_constant
        -  An_terms
        * (phis[0] ** 2 * np.exp(phis[0] * x) + Cn * phis[1] ** 2 * np.exp(phis[1] * x))
        * (2 * radius / n) ** 2
        * np.cos(n * theta / 2),
        axis=0
    )

def stress_x_theta(An_terms, Cn, phis, radius, integration_constant, x, theta):
    n = create_n_array(phis)

    return np.sum(
            integration_constant
            - An_terms
            * (phis[0] * np.exp(phis[0] * x) + Cn * phis[1] * np.exp(phis[1] * x))
            * (2 * radius / n)
            * np.sin(n * theta / 2),
            axis=0
        )


def main():
    pass


if __name__ == "__main__":
    main()


# End
    