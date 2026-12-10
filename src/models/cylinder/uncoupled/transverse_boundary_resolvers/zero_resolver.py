import numpy as np
from .protocol import TransverseStressBoundaryResolver

class ZeroStressBoundaryResolver(TransverseStressBoundaryResolver):
    def resolve_transverse_stresses(self, xs: np.ndarray) -> np.ndarray:
        return np.array(0)