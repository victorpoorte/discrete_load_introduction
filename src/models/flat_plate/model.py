import numpy as np


from ..base_model import BaseDiscreteLoadModel, Laminate

from .load import FlatPlateLoad, FlatPlateLoadConfiguration
from .geometry import FlatPlateGeometry
from .function_sets import FunctionSet
from .single_loaded.model_functions import FLAT_PLATE_FUNCTIONS
from .multi_loaded.model_functions import FLAT_PLATE_MULTI_LOADED_FUNCTIONS


def broadcast_arrays(An_terms, Cn, phis, x, y):
    x = np.asarray(x)[np.newaxis, ..., np.newaxis]
    y = np.asarray(y)[np.newaxis, np.newaxis, ...]
    An_terms = An_terms[..., np.newaxis, np.newaxis]
    Cn = Cn[..., np.newaxis, np.newaxis]
    phis = phis[..., np.newaxis, np.newaxis]
    
    return An_terms, Cn, phis, x, y


class FunctionSetFactory():
    def get_function_set(self, load_configuration: FlatPlateLoadConfiguration) -> FunctionSet:
        if load_configuration.number_of_loading_points == 1:
            return FLAT_PLATE_FUNCTIONS
        return FLAT_PLATE_MULTI_LOADED_FUNCTIONS


class FlatPlateModel(BaseDiscreteLoadModel):
    geometry: FlatPlateGeometry
    load: FlatPlateLoad
    
    def __init__(self, geometry: FlatPlateGeometry, load: FlatPlateLoad, load_configuration: FlatPlateLoadConfiguration, laminate: Laminate, number_summation_terms: int = 180) -> None:
        super().__init__(geometry, load, load_configuration, laminate)
        self.number_summation_terms = number_summation_terms
        self._define_function_set()

        # Unpack laminate entries
        a11 = laminate.A[0, 0]
        a12 = laminate.A[0, 1]
        a22 = laminate.A[1, 1]
        a66 = laminate.A[2, 2]

        # Compute in plane compliance entries
        self.beta = self.function_set.compute_beta(a11, a22, a12, a66)
        self.gamma = self.function_set.compute_gamma(a11, a22)

        # Compute model summation terms and integration constants
        self.phis = self.function_set.compute_phis(self.geometry.width, self.beta, self.gamma, self.number_summation_terms)
        self.Ko = self.function_set.compute_Ko(self.load.discrete, self.load.longitudinal_stress, self.geometry.width, self.laminate.thickness)
        self.Cn = self.function_set.compute_Cn_terms(self.phis)
        self.An = self.function_set.compute_An_terms(self.geometry, self.laminate, self.load, self.load_configuration, self.phis, self.Cn)

    def __str__(self) -> str:
        return "Flat-Plate"
    
    @property
    def far_field_transverse(self):
        return self.load.transverse_stress

    def _define_function_set(self):
        self.function_set = FunctionSetFactory().get_function_set(self.load_configuration)

        return self.function_set


    def stress_longitudinal(self, x: float, y: float) -> np.ndarray:
        An, Cn, phis, x, y = broadcast_arrays(self.An, self.Cn, self.phis, x, y)
        return self.function_set.stress_x(
            An, self.Ko, Cn, phis, self.geometry.width, x, y
        )

    def stress_transverse(self, x: float, y: float) -> np.ndarray:
        An, Cn, phis, x, y = broadcast_arrays(self.An, self.Cn, self.phis, x, y)
        integration_constant = self.function_set.transverse_integration_constant(
            An, Cn, phis, self.geometry.width, x, y,
        )
        return self.function_set.stress_y(
            An, Cn, phis, self.geometry.width, integration_constant, self.load.transverse_stress, x, y,
        )

    def shear(self, x: float, y: float) -> np.ndarray:
        An, Cn, phis, x, y = broadcast_arrays(self.An, self.Cn, self.phis, x, y)
        integration_constant = self.function_set.shear_integration_constant(
            An, Cn, phis, self.geometry.width, x, y,
        )
        return self.function_set.stress_xy(
            An, Cn, phis, self.geometry.width, integration_constant, x, y,
        )
    
    def drop_summation_terms(self, indices: list[int]):
        for i in indices:
            self.An[i] = 0