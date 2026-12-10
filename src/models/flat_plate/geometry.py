
from dataclasses import dataclass
import numpy as np

class LoadConfig:
    ...

@dataclass
class FlatPlateGeometry:
    width: float
    length: float
    load_config: LoadConfig

    def create_long_coords(self, steps: int) -> np.ndarray:
        return np.linspace(0, self.length, steps)
    
    @property
    def coords_normaliser_long(self) -> float:
        return self.length
    
    def create_transverse_coords(self, steps: int) -> np.ndarray:
        return np.linspace(0, self.width, steps)
    
    @property
    def coords_normaliser_trans(self) -> float:
        return self.width
    
    @property
    def transverse_extraction_location(self) -> float:
        return self.width / 2
