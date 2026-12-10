from typing import Protocol
import numpy as np

from ....flat_plate.geometry import FlatPlateGeometry
from ....flat_plate.load import FlatPlateLoad
from ....flat_plate.multi_loaded.load_configuration import LoadConfiguration
from ....flat_plate.model import FlatPlateModel

class CylinderLoadConfiguration(Protocol):
    number_of_loading_points: int
    load_introduction_angle: float

class CylinderGeometry(Protocol):
    radius: float
    length: float

class CylinderLoad(Protocol):
    discrete: float
    pressure: float

class Laminate(Protocol):
    ...


class TransverseBoundaryResolver:
    def __init__(self, cylinder_geometry: CylinderGeometry, laminate: Laminate, load: CylinderLoad, load_configuration: CylinderLoadConfiguration, number_of_summation_terms: int = 500, edge_length_factor: float = 7) -> None:
        self.geometry = cylinder_geometry
        self.laminate = laminate
        self.load = load
        self.load_configuration = load_configuration

        self.number_of_summation_terms = number_of_summation_terms
        self.edge_length_factor = edge_length_factor

    def resolve_transverse_stresses(self, xs: np.ndarray) -> np.ndarray:
        
        # Define load configuretion
        number_of_loading_points = 2
        load_introduction_width = self.load_configuration.load_introduction_angle * self.geometry.radius
        angle_per_section = 2 * np.pi / self.load_configuration.number_of_loading_points
        angle_between_loading_points = (angle_per_section - self.load_configuration.load_introduction_angle)
        load_spacing = angle_between_loading_points * self.geometry.radius

        # Define load
        load_per_discrete_point = self.load.discrete / self.load_configuration.number_of_loading_points
        plate_load = load_per_discrete_point * number_of_loading_points
        long_stress, trans_stress = 0, 0
        plate_load = FlatPlateLoad(plate_load, long_stress, trans_stress)


        # Define plate geometry
        left_first_load_offset = self.edge_length_factor * (load_spacing + 2 * load_introduction_width)
        plate_length = self.geometry.length
        plate_width = 2 * load_introduction_width + 2 * left_first_load_offset + load_spacing
        plate_geometry = FlatPlateGeometry(plate_width, plate_length, None)
        
        plate_load_configuration = LoadConfiguration(load_introduction_width, number_of_loading_points, left_first_load_offset, load_spacing)


        model = FlatPlateModel(plate_geometry, plate_load, plate_load_configuration, self.laminate, number_summation_terms=self.number_of_summation_terms)

        return model.stress_transverse(xs.flatten(), plate_geometry.width / 2)