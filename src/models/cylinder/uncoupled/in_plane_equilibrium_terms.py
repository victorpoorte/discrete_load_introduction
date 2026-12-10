import numpy as np

def compute_alpha(number_of_loading_points):
    return 2 * np.pi / number_of_loading_points

def compute_beta(A_matrix):
    # Unpack matrix
    A11 = A_matrix[0,0]
    A22 = A_matrix[1,1]
    A12 = A_matrix[0,1]
    A66 = A_matrix[2,2]

    return (A11 * A22 - A12 ** 2) / (A11 * A66) - 2 * A12 / A11

def compute_gamma(A_matrix):

    return A_matrix[1,1] / A_matrix[0,0]