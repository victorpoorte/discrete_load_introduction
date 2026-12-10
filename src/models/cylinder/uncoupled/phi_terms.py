import numpy as np

def create_n_array(phis):
    phis_shape = phis.shape
    return np.arange(1, phis_shape[1]+1).reshape(phis.shape[1:])

def compute_phis(radius, beta, gamma, number_of_waves):
    n = np.arange(1, number_of_waves+1)

    return (
        -1 / np.sqrt(2)
        * n * np.pi / (2 * np.pi * radius)
        * np.sqrt(beta + np.array([[1], [-1]]) * np.sqrt(beta ** 2 - (4 * gamma+0J)))
    )



def main():
    pass


if __name__ == "__main__":
    main()


# End