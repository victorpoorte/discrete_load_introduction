import numpy as np

class Geometry:
    radius: float

class Load:
    pressure: float


class Laminate:
    thickness: float

def compute_hoop_stress(load: Load, laminate: Laminate, geometry: Geometry):
    return (
        (2 * geometry.radius * load.pressure)
        / (2 * laminate.thickness)
    )    

def compute_longitudinal_stress(load: Load, laminate: Laminate, geometry: Geometry):
    return (
        (geometry.radius ** 2 * np.pi * load.pressure)
        / (2 * np.pi * geometry.radius * laminate.thickness)
    )
