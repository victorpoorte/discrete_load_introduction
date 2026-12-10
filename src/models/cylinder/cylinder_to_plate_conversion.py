from ..flat_plate.geometry import FlatPlateGeometry
from ..flat_plate.load import FlatPlateLoad, FlatPlateLoadConfiguration

from ..cylinder.geometry import CylinderGeometry
from ..cylinder.loading import CylinderLoad, CylinderLoadConfiguration

from .support_functions import compute_hoop_stress, compute_longitudinal_stress

class Laminate:
    ...

def cylinder_to_flat_plate_geometry(geometry: CylinderGeometry, load: CylinderLoad, load_config: CylinderLoadConfiguration, laminate: Laminate) -> FlatPlateGeometry:
    width = geometry._load_section_angle * geometry.radius
    length = geometry.length
    load_config = cylinder_to_flat_plate_load_config(
        geometry, load, load_config, laminate
    )

    return FlatPlateGeometry(width, length, load_config)

def cylinder_to_flat_plate_load(geometry: CylinderGeometry, load: CylinderLoad, load_config: CylinderLoadConfiguration, laminate: Laminate) -> FlatPlateLoad:
    discrete = load.discrete / load_config.number_of_loading_points
    long_stress = compute_longitudinal_stress(load, laminate, geometry)
    tran_stress = compute_hoop_stress(load, laminate, geometry)

    return FlatPlateLoad(discrete, long_stress, tran_stress)

def cylinder_to_flat_plate_load_config(geometry: CylinderGeometry, load: CylinderLoad, load_config: CylinderLoadConfiguration, laminate: Laminate) -> FlatPlateLoadConfiguration:
    load_introduction_width = geometry.radius * load_config.load_introduction_angle
    number_of_loading_points = 1

    return FlatPlateLoadConfiguration(load_introduction_width, number_of_loading_points)

def cylinder_to_plate(
    geometry: CylinderGeometry, load: CylinderLoad, load_config: CylinderLoadConfiguration, laminate: Laminate
) -> tuple[FlatPlateGeometry, FlatPlateLoad, FlatPlateLoadConfiguration]:
    return (
        cylinder_to_flat_plate_geometry(geometry, load, load_config, laminate),
        cylinder_to_flat_plate_load(geometry, load, load_config, laminate),
        cylinder_to_flat_plate_load_config(geometry, load, load_config, laminate),
    )