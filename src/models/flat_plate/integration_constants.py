import numpy as np

from .phi_terms import create_n_array


def traverse_stress_integration_constant(
    An_terms, Cn, phis, plate_width, x, y
):
    n = create_n_array(phis)

    return (
        An_terms
        * (
            phis[0] ** 2 * np.exp(phis[0] * x)
            + Cn * phis[1]**2 * np.exp(phis[1]*x)
        )
        * (plate_width / (n * np.pi)) ** 2
        * np.cos(n * np.pi)
    )

def shear_stress_integration_constant(
    An_terms, Cn, phis, plate_width, x, y
):
    return 0

def compute_Cn_terms(phis):
    return - phis[0] / phis[1]


def main():
    pass


if __name__ == "__main__":
    main()


# End
    