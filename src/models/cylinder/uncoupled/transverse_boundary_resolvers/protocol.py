from abc import ABC
import numpy as np

class TransverseStressBoundaryResolver(ABC):
    def resolve_transverse_stresses(self, xs: np.ndarray) -> np.ndarray:
        ...