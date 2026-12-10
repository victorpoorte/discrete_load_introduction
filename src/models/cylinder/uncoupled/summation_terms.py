import numpy as np

from .phi_terms import create_n_array


def compute_An_terms(load, thickness, radius, phis, Cn, number_of_loading_points, load_introduction_angle):
    n = create_n_array(phis)
    
    i = np.arange(1, number_of_loading_points)
    i = np.tile(i, (n.shape[0], 1))

    return (
        load / (thickness * number_of_loading_points * np.pi * load_introduction_angle * radius)
        * (1 + Cn) ** (-1)
        * (2 / n)
        * np.sin(n * load_introduction_angle / 4)
        * (
            1 + 
            + np.cos(n * np.pi)
            + np.sum(
                2 * np.cos(
                    np.pi * n[:,np.newaxis] * i / number_of_loading_points
                ),
                axis=1
            )
        )
    )

def main():
    pass


if __name__ == "__main__":
    main()


# End
    