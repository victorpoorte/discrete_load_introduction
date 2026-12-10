
import numpy as np

def compute_phis_i(beta, gamma, t):
    return (
        -1 / np.sqrt(2)
        * t
        * np.sqrt(
            beta
            + np.array([[1], [-1]]) * np.sqrt(beta ** 2 - (4 * gamma+0J))
        )
    )

def compute_phis_o(beta, gamma, zeta, kappa, xi, eta, t):

    zero = np.zeros_like(t)

    # Reshape the arrays to match the summation terms
    reshape = np.ones_like(t)
    beta *= reshape
    gamma *= reshape
    zeta *= reshape
    kappa *= reshape
    xi *= reshape
    eta *= reshape

    t8 = eta*zeta
    t7 = zero
    t6 = (-eta*t**2*beta*zeta-t**2*eta*kappa*zeta)
    t5 = zero
    t4 = (t**4*beta*eta*kappa*zeta+t**4*eta*gamma*zeta+t**4*eta*xi*zeta+1)
    t3 = zero
    t2 = (-t**6*beta*eta*xi*zeta-t**6*eta*gamma*kappa*zeta)
    t1 = zero
    t0 = t**8*xi*gamma*eta*zeta

    polynomials = np.array([t8, t7, t6, t5, t4, t3, t2, t1, t0])

    return np.apply_along_axis(np.roots, 0, polynomials)


# End
    