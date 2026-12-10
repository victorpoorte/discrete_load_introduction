from typing import Protocol
import numpy as np

from ..phi_terms import create_n_array

class Load(Protocol):
    discrete: float

class Geometry(Protocol):
    width: float

class Laminate(Protocol):
    thickness: float

class LoadConfiguration(Protocol):
    load_introduction_width: float
    number_of_loading_points: float
    left_first_load_offset: float
    load_spacing: float

def compute_An_terms(geometry: Geometry, laminate: Laminate, load: Load, load_configuration: LoadConfiguration, phis: np.ndarray, Cn: np.ndarray):
    
    # Create summation term array
    n: np.ndarray = create_n_array(phis)

    # Unpack variables
    plate_width = geometry.width
    plate_thickness = laminate.thickness
    load_introduction_width = load_configuration.load_introduction_width
    number_of_loading_points = load_configuration.number_of_loading_points
    left_first_load_offset = load_configuration.left_first_load_offset
    load_spacing = load_configuration.load_spacing

    # Summation integer for number of loading points
    i = np.tile(np.arange(0, number_of_loading_points), (n.shape[0], 1))

    return (
        (load.discrete / (load_introduction_width * plate_thickness * number_of_loading_points))
        * (1 + Cn) ** (-1)
        * (2 / (n * np.pi))
        * np.sum(
            np.sin(n[:,np.newaxis] * np.pi * (left_first_load_offset + i * load_spacing + load_introduction_width * (1 + i)) / plate_width)
            -np.sin(n[:,np.newaxis] * np.pi * (left_first_load_offset + i * load_spacing + i * load_introduction_width) / plate_width),
            axis=1
        )
    )


def main():
    pass


if __name__ == "__main__":
    main()


# End
    