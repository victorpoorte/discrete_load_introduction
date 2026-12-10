from typing import Protocol
import numpy as np

from ..support_functions import compute_hoop_stress, compute_longitudinal_stress

from ...base_model import BaseDiscreteLoadModel, Laminate

from .average_stress import compute_Ko
from .phi_terms import compute_phis
from .in_plane_equilibrium_terms import compute_alpha, compute_beta, compute_gamma
from .integration_constants import traverse_stress_integration_constant, shear_stress_integration_constant, compute_Cn_terms
from .summation_terms import compute_An_terms
from .stress_functions import stress_x, stress_theta, stress_x_theta
from .transverse_boundary_resolvers.protocol import TransverseStressBoundaryResolver
from .transverse_boundary_resolvers.zero_resolver import ZeroStressBoundaryResolver


class LoadConfiguration(Protocol):
    number_of_loading_points: int
    load_introduction_angle: float

class CylinderGeometry:
    radius: float
    length: float

class CylinderLoad:
    discrete: float
    pressure: float


def broadcast_arrays(An_terms, Cn, phis, x, y):
    x = np.asarray(x)[np.newaxis, ..., np.newaxis]
    y = np.asarray(y)[np.newaxis, np.newaxis, ...]
    An_terms = An_terms[..., np.newaxis, np.newaxis]
    Cn = Cn[..., np.newaxis, np.newaxis]
    phis = phis[..., np.newaxis, np.newaxis]
    
    return An_terms, Cn, phis, x, y


class UncoupledCylinderModel(BaseDiscreteLoadModel):
    
    def __init__(self, geometry: CylinderGeometry, load: CylinderLoad, load_configuration: LoadConfiguration, laminate: Laminate, number_summation_terms: int = 180, boundary_condition_resolver: TransverseStressBoundaryResolver = ZeroStressBoundaryResolver()) -> None:
        super().__init__(geometry, load, load_configuration, laminate)
        self.number_summation_terms = number_summation_terms

        self.geometry: CylinderGeometry
        self.load: CylinderLoad
        self.load_configuration: LoadConfiguration

        # Compute in plane compliance entries
        self.beta = compute_beta(laminate.A)
        self.gamma = compute_gamma(laminate.A)

        # Compute model summation terms and integration constants
        self.phis = compute_phis(self.geometry.radius, self.beta, self.gamma, self.number_summation_terms)
        self.Ko = (
            compute_Ko(load, self.geometry, self.laminate, self.load_configuration)
        )
        self.Cn = compute_Cn_terms(self.phis)
        self.An = compute_An_terms(self.load.discrete, self.laminate.thickness, self.geometry.radius, self.phis, self.Cn, self.load_configuration.number_of_loading_points, self.load_configuration.load_introduction_angle)

        # Define the transverse boundary condition resolver
        self.transverse_boundary_resolver = boundary_condition_resolver

    def __str__(self) -> str:
        return "Cylinder-Uncoupled"

    @property
    def far_field_transverse(self):
        return self.hoop_stress_due_pressure

    @property
    def hoop_stress_due_pressure(self):
        return compute_hoop_stress(self.load, self.laminate, self.geometry)

    @property
    def longitudinal_stress_due_pressure(self):
        return compute_longitudinal_stress(self.load, self.laminate, self.geometry)


    def stress_longitudinal(self, x: float, theta: float) -> float:
        An, Cn, phis, x, theta = broadcast_arrays(self.An, self.Cn, self.phis, x, theta)
        return stress_x(
            An, self.Ko, Cn, phis, x, theta
        )

    def stress_transverse(self, x: float, theta: float) -> float:
        An, Cn, phis, x, theta = broadcast_arrays(self.An, self.Cn, self.phis, x, theta)
        integration_constant = traverse_stress_integration_constant(
            An, Cn, phis, self.geometry.radius, self.load_configuration.number_of_loading_points, x, theta,
        )

        # Define the transverse stress function, accounts for load interaction
        integration_function = self.determine_transverse_boundary_integration_function(x)

        return stress_theta(
            An, Cn, phis, self.geometry.radius, integration_constant, self.hoop_stress_due_pressure, integration_function, x, theta,
        )

    def shear(self, x: float, theta: float) -> float:
        An, Cn, phis, x, theta = broadcast_arrays(self.An, self.Cn, self.phis, x, theta)
        integration_constant = shear_stress_integration_constant(
            An, Cn, phis, x, theta,
        )
        return stress_x_theta(
            An, Cn, phis, self.geometry.radius, integration_constant, x, theta,
        )
    
    def determine_transverse_boundary_integration_function(self, xs: np.ndarray):
        f_x = self.transverse_boundary_resolver.resolve_transverse_stresses(xs)
        f_x = f_x.flatten()[np.newaxis, ..., np.newaxis]

        return f_x