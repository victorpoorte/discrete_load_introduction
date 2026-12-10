from typing import Protocol
import numpy as np

from ..phi_terms import create_n_array

class Load(Protocol):
    discrete: float

class Geometry(Protocol):
    width: float
    load_width: float

class Laminate(Protocol):
    thickness: float

class LoadConfiguration(Protocol):
    load_introduction_width: float

def compute_An_terms(geometry: Geometry, laminate: Laminate, load: Load, load_configuration: LoadConfiguration, phis: np.ndarray, Cn: np.ndarray):
    n = create_n_array(phis)

    return (
        (load.discrete / (load_configuration.load_introduction_width * laminate.thickness))
        * (1 / (1 + Cn)) 
        * (2 / (n * np.pi))
        * 2
        * np.cos(n * np.pi / 2)
        * np.sin(n * np.pi * load_configuration.load_introduction_width / (2 * geometry.width))
    )


def main():
    pass


if __name__ == "__main__":
    main()


# End
    