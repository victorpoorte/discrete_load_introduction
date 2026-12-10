import numpy as np

from dataclasses import dataclass


@dataclass
class CylinderLoadConfiguration:
    load_introduction_angle: float
    number_of_loading_points: int

    @property
    def load_section_angle(self):
        return np.pi * 2 / self.number_of_loading_points
    
    @property
    def load_spacing_angle(self):
        return self.load_section_angle - self.load_introduction_angle

@dataclass
class CylinderLoad:
    discrete: float
    pressure: float