
from typing import Protocol
import numpy as np

from .load import Load

class Geometry(Protocol):
    radius: float

class Laminate(Protocol):
    thickness: float

class LoadConfiguration(Protocol):
    number_of_loading_points: int


def compute_Ko(load: Load, geometry: Geometry, laminate: Laminate, load_configuration: LoadConfiguration):
    surface = geometry.radius * 2 * np.pi * laminate.thickness
    axial_pressure_load = load.pressure * np.pi * geometry.radius ** 2
    total_axial_load = axial_pressure_load + load.discrete
    return total_axial_load / surface
