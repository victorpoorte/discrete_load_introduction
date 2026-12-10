import numpy as np

from dataclasses import dataclass


class LoadConfig:
    number_of_loading_points: int

@dataclass
class CylinderGeometry:
    radius: float
    length: float
    load_config: LoadConfig

    @property
    def transverse_extraction_location(self):
        return 0
    
    def create_long_coords(self, steps: int) -> np.ndarray:
        return np.linspace(0, self.length, steps)
    
    @property
    def coords_normaliser_long(self) -> float:
        return self.length

    def create_transverse_coords(self, steps: int) -> np.ndarray:
        return np.linspace(
            -self._load_section_angle / 2,
            self._load_section_angle / 2,
            steps,
        )
    
    @property
    def coords_normaliser_trans(self) -> float:
        return self._load_section_angle
    
    @property
    def _load_section_angle(self):
        return 2 * np.pi / self.load_config.number_of_loading_points
