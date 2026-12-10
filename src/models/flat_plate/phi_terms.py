import numpy as np

def create_n_array(phis):
    phis_shape = phis.shape
    return np.arange(1, phis_shape[1]+1).reshape(phis.shape[1:])

def compute_beta(A11, A22, A12, A66):
    return (A11 * A22 - A12 ** 2) / (A11 * A66) - 2 * A12 / A11

def compute_gamma(A11, A22):
    return A22 / A11

def compute_phis(plate_width, beta, gamma, number_of_waves):
    n = np.arange(1, number_of_waves+1)

    return (
        -1 / np.sqrt(2)
        * n * np.pi / plate_width
        * np.sqrt(beta + np.array([[1], [-1]]) * np.sqrt(beta ** 2 - (4 * gamma+0J)))
    )


def main():
    pass


if __name__ == "__main__":
    main()


# End